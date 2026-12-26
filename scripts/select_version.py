"""Apply human visual ratings to a pair. Reads a JSON object or array on stdin."""
import json
import sys

WEIGHTS = dict(overall=40, identity=10, expression=15, anatomy=10,
               light=15, texture=5, target=5)


def score(values):
    if not isinstance(values, dict) or set(values) != set(WEIGHTS):
        return None
    if any(type(v) is not int or not 0 <= v <= 5 for v in values.values()):
        return None
    return sum(values[k] * w for k, w in WEIGHTS.items()) // 5


def legacy_decide(row):
    new, old = row.get('candidate'), row.get('baseline')
    n, b = score(new), score(old)
    result = dict(id=row.get('id'), candidate_score=n, baseline_score=b,
                  quality='review', decision='keep')
    if row.get('gate') == 'fail' or (n is not None and
            (n < 65 or any(new[k] < 4 for k in ('overall','identity','expression','anatomy','light')))):
        result['quality'] = 'reject'
    elif row.get('gate') == 'pass' and n is not None and n >= 80:
        result['quality'] = 'pass'
    if row.get('prefer_baseline') is True:
        result['reason'] = 'user_preference'
    elif result['quality'] != 'pass':
        result['reason'] = result['quality']
    elif b is None or row.get('comparable') is not True:
        result['reason'] = 'unverified'
    elif row.get('whole') != 'better' or new['overall'] < old['overall']:
        result['reason'] = 'no_clear_overall_gain'
    elif row.get('target_better') is not True or new['target'] < old['target']:
        result['reason'] = 'target_not_improved'
    elif row.get('no_regression') is not True or any(new[k] < old[k] for k in WEIGHTS):
        result['reason'] = 'regression_or_unknown'
    elif n - b < 3:
        result['reason'] = 'small_gain'
    else:
        result.update(decision='replace', reason='clear_gain')
    # A user selection belongs to this pair only. Never turn it into a quality label.
    pref = row.get('preference')
    if pref not in (None, 'candidate', 'baseline'):
        raise ValueError('Invalid preference for %s' % row.get('id'))
    legacy = row.get('prefer_baseline') is True
    if legacy and pref == 'candidate':
        result.update(selected=None, selection_source='conflict')
    elif legacy or pref is not None:
        result.update(selected=pref or 'baseline', selection_source='user')
    else:
        result.update(selected='candidate' if result['decision'] == 'replace' else 'baseline',
                      selection_source='rule')
    result['needs_second_look'] = (
        result['selection_source'] == 'rule' and result['quality'] == 'pass'
        and b is not None and row.get('comparable') is True and row.get('whole') == 'tie'
        and not str(row.get('second_look') or '').strip())
    return result


def decide(row):
    if 'schema' not in row and not any(k in row for k in ('realism','appeal','fidelity')):
        return legacy_decide(row)
    if row.get('schema') != 'v4':
        raise ValueError('Expected schema v4')
    gates = (row.get('fidelity'), row.get('gate'))
    ratings = (row.get('realism'), row.get('appeal'))
    quality = 'reject' if 'fail' in gates else 'pass' if gates == ('pass','pass') else 'review'
    result = dict(id=row.get('id'), quality=quality, decision='keep', needs_second_look=False)
    if quality != 'pass':
        reason = quality
    elif (row.get('comparable') is not True or not str(row.get('evidence') or '').strip()
          or any(v not in ('better','tie','worse') for v in ratings)):
        reason = 'unverified'
    elif ratings == ('tie','tie') or set(ratings) == {'better','worse'}:
        reason = 'tie' if ratings[0] == 'tie' else 'tradeoff'
        result['needs_second_look'] = not str(row.get('second_look') or '').strip()
    elif 'worse' in ratings or row.get('no_regression') is not True:
        reason = 'regression_or_unknown'
    elif row.get('target_met') is not True:
        reason = 'target_unmet'
    else:
        reason = 'both' if ratings[0] == ratings[1] else 'realism' if ratings[0] == 'better' else 'appeal'
        result['decision'] = 'replace'
    pref = row.get('preference')
    if pref not in (None,'baseline','candidate'):
        raise ValueError('Invalid preference')
    if row.get('prefer_baseline') is True:
        if pref == 'candidate':
            return dict(result, reason=reason, selected=None, selection_source='conflict', needs_second_look=False)
        pref = 'baseline'
    if pref:
        result['needs_second_look'] = False
    return dict(result, reason=reason, selected=pref or ('candidate' if result['decision']=='replace' else 'baseline'),
                selection_source='user' if pref else 'rule')


if __name__ == '__main__':
    data = json.load(sys.stdin)
    print(json.dumps([decide(r) for r in data] if isinstance(data, list) else decide(data)))
