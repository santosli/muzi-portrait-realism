# Muzi Portrait Realism

**English** · [简体中文](README.zh-CN.md)

A portable [Agent Skill](https://agentskills.io/specification) for natural portrait editing. Start with the light in the scene, then decide what to retouch. By default, you get the original and one natural-looking edit so you can choose between them.

**36 comparisons** · [Install](#install) · [Editing prompts](#editing-prompts) · [Illustration to photo](#illustration-to-photo) · [Gallery](#gallery) · [Choosing a version](#choosing-a-version)

**01 · Look at the nose and the cheek on the right.** The edit softens two bright spots. The lips and pearl earring still catch the light.

![Original on the left and retouched portrait on the right, with softer highlights on the nose and cheek](assets/examples/skin-highlights.jpg)

[Selfies and candid shots](#selfies-and-candid-shots) · [Professional headshots](#professional-headshots) · [Night portraits](#night-portraits) · [Travel and street photography](#travel-and-street-photography) · [Cosplay](#cosplay) · [Couples and documentary portraits](#couples-and-documentary-portraits)

After installation, attach a portrait and try this prompt.

> Soften only the two brightest reflections on the nose and the cheek on the right side of the frame. Keep the smile, skin tone, lip gloss and catchlights. Show the original and the edit, both full frame and close up.

<a name="安装"></a>

## Install

Choose one personal installation path for your client. Run the matching command in a macOS or Linux terminal with Git installed.

| Client | Personal skill directory | How to start |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$muzi-portrait-realism` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | Describe the portrait edit you want |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/muzi-portrait-realism` |

**Codex and Gemini CLI** share this installation.

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.agents/skills/muzi-portrait-realism"
```

**Claude Code**

```sh
git clone https://github.com/santosli/muzi-portrait-realism.git "$HOME/.claude/skills/muzi-portrait-realism"
```

For other Agent Skills clients, put the repository in the client's skills directory as `muzi-portrait-realism/` with [SKILL.md](SKILL.md) at its root. Start a fresh session. The optional `agents/openai.yaml` supplies Codex UI metadata only.

**What works in your setup?** A text model can write prompts from a description. Vision adds photo critique and comparison. Direct retouching requires a connected editor that accepts the source image. The skill does not bundle a model or API key.

If your app cannot install skills, paste the instructions from [SKILL.md](SKILL.md) into the conversation and use a prompt below. Only attach images you have permission to use.

<a name="修前修后"></a>

## Editing prompts

All portraits on this page were generated or redrawn with AI. Examples 01–04 isolate individual issues, 05 comes from an everyday prompt, and 06 starts with an illustration. Click any image to enlarge it.

### 02 · A sunset portrait that looks like a flash shot

| Before | After |
| :---: | :---: |
| ![Desert sunset, before](assets/examples/sunset-before.webp) | ![Desert sunset, after](assets/examples/sunset-after.webp) |

Compare the brightness of the face and shoulders. The edit reduces frontal fill while preserving the sheen of the headpiece, eye makeup and necklace.

> Reduce the white fill on the face so the face and shoulders share the same sunset light. Preserve the skin tone, eye makeup and gold reflections.

### 03 · A white outline around short hair

| Before | After |
| :---: | :---: |
| ![Chef in a kitchen, before](assets/examples/chef-before.webp) | ![Chef in a kitchen, after](assets/examples/chef-after.webp) |

Follow the hairline down to the ears. In the edit, only a few strands at the upper left catch the backlight. The mole, stubble and smile are still there.

> Remove the continuous white rim around the hair. Preserve the backlight from the upper left and the fine stray hairs. Keep the hairstyle, stubble and expression.

### 04 · Ring lights in a window portrait

![Window portrait with three eye details showing the original, a generic brighter-eye prompt and a window reflection](assets/examples/window-catchlights.jpg)

Read the close-ups from top to bottom. The original shows two white rings. Asking for “more expressive eyes” also lengthened the lashes. Specifying the window reflection kept the relaxed expression.

> Replace the white rings in the eyes with a small, soft reflection from the window on the left. Keep the gaze, eyelid position and lash length unchanged.

### 05 · Backlight on hair, fur and metal

| Before | After |
| :---: | :---: |
| ![Knight outside a castle, before](assets/examples/knight-before.webp) | ![Knight outside a castle, after](assets/examples/knight-after.webp) |

The original already looks good. On the left side of the edited frame, light shines through red hair, picks out fine strands of fur and glints along a short edge of the armor. Zoom out. Which version captures the moment you wanted?

> Keep the tilt of the head, the hand on the sword and the castle behind the subject. Let one angled light catch the hair, fur collar and shoulder armor according to each material.

<a name="插画转真人"></a>

## Illustration to photo

**06 · A café portrait**

| Illustration | Photographic edit |
| :---: | :---: |
| ![Woman resting her chin on her hand in a café, illustration](assets/examples/cafe-before.webp) | ![Woman resting her chin on her hand in a café, photographic edit](assets/examples/cafe-after.webp) |

Check three details beyond the face. The window stays on the right, the hand with the watch still supports the chin, and the cup, notebook and vase remain in order.

> Turn this illustration into a photographic portrait. Keep the short hair, slightly raised gaze and hand under the chin. Preserve the camera angle and framing, with the window on the right.

**Changing the outfit and setting?** Upload three references in order and give each one a specific role.

> Use image 1 for the person’s face and build, image 2 for the pose and setting, and image 3 for the clothing only. Let the window light fall across the face, cuffs and pages of the book.

<a name="场景图库"></a>

## Gallery

These 30 pairs show **the original on the left and the edit on the right**. Expand each section for four more examples. The first three categories use deliberately simulated flaws. The last three use everyday prompts. Some changes are subtle, and you may prefer the original.

[Selfies and candid shots](#selfies-and-candid-shots) · [Professional headshots](#professional-headshots) · [Night portraits](#night-portraits) · [Travel and street photography](#travel-and-street-photography) · [Cosplay](#cosplay) · [Couples and documentary portraits](#couples-and-documentary-portraits)

<a name="自拍与随拍"></a>

### Selfies and candid shots

**Simulated flaw** · Compare overhead subway lights with the shade of an umbrella. Does the light on the face fit the scene?

**07 · Subway selfie**  Look at the shadow beside the nose. The face and neck now look like they’re under the same overhead lights.

| Before | After |
| :---: | :---: |
| ![Subway selfie, before](assets/gallery/subway-before.webp) | ![Subway selfie, after](assets/gallery/subway-after.webp) |

<details>
<summary>Show 4 more · Coffee by the window, Under an umbrella, Park bench, Seaside walk</summary>

**08 · Coffee by the window**  The bright spots on the cheek and nose soften. The small mole on the left and the shine on the lips remain visible.

| Before | After |
| :---: | :---: |
| ![Coffee by the window, before](assets/gallery/coffee-before.webp) | ![Coffee by the window, after](assets/gallery/coffee-after.webp) |

**09 · Under an umbrella**  Softening the glare on the forehead brings out the brow and nose. Notice how the light on the hand changes too.

| Before | After |
| :---: | :---: |
| ![Under an umbrella, before](assets/gallery/umbrella-before.webp) | ![Under an umbrella, after](assets/gallery/umbrella-after.webp) |

**10 · Park bench**  Zoom in on the eyes. The white rings shrink, and the eyelids shift slightly as well.

| Before | After |
| :---: | :---: |
| ![Park bench, before](assets/gallery/park-before.webp) | ![Park bench, after](assets/gallery/park-after.webp) |

**11 · Seaside walk**  Trace the curls against the sky. The thin white outline disappears.

| Before | After |
| :---: | :---: |
| ![Seaside walk, before](assets/gallery/coast-before.webp) | ![Seaside walk, after](assets/gallery/coast-after.webp) |

</details>

<a name="职业头像"></a>

### Professional headshots

**Simulated flaw** · Shrink each portrait to the size of a profile picture. Which changes can you still see?

**12 · Pianist**  The black dress and piano make the original face look especially bright. The edit restores shadows under the eyes, beside the nose and around the collarbones.

| Before | After |
| :---: | :---: |
| ![Pianist, before](assets/gallery/pianist-before.webp) | ![Pianist, after](assets/gallery/pianist-after.webp) |

<details>
<summary>Show 4 more · Lawyer, Designer, Architect, Director</summary>

**13 · Lawyer**  With less frontal glare, you can see where the thin frames rest on the nose.

| Before | After |
| :---: | :---: |
| ![Lawyer, before](assets/gallery/lawyer-before.webp) | ![Lawyer, after](assets/gallery/lawyer-after.webp) |

**14 · Designer**  The difference is subtle. Compare the catchlights, then check the mole on the cheek.

| Before | After |
| :---: | :---: |
| ![Designer, before](assets/gallery/designer-before.webp) | ![Designer, after](assets/gallery/designer-after.webp) |

**15 · Architect**  The hair stays silver. Bright streaks blend into the hair, with softer transitions at the temples.

| Before | After |
| :---: | :---: |
| ![Architect, before](assets/gallery/architect-before.webp) | ![Architect, after](assets/gallery/architect-after.webp) |

**16 · Director**  The highlights on the nose and cheek soften while the lips, earrings and red jacket retain distinct textures.

| Before | After |
| :---: | :---: |
| ![Director, before](assets/gallery/director-before.webp) | ![Director, after](assets/gallery/director-after.webp) |

</details>

<a name="夜景人像"></a>

### Night portraits

**Simulated flaw** · Find the light source, then follow it across the hair, cheeks and collar.

**17 · Under a streetlamp**  A warm lamp sits at the upper left. On the right, the hair facing the lamp glows gold and the far side fades into the dark.

| Before | After |
| :---: | :---: |
| ![Under a streetlamp, before](assets/gallery/streetlamp-before.webp) | ![Under a streetlamp, after](assets/gallery/streetlamp-after.webp) |

<details>
<summary>Show 4 more · Candlelit dinner, Night market vendor, At the desk after dark, Neon street</summary>

**18 · Candlelit dinner**  Cool white spots fade from the nose and cheek. The candle still casts a warm glow under the chin.

| Before | After |
| :---: | :---: |
| ![Candlelit dinner, before](assets/gallery/candlelight-before.webp) | ![Candlelit dinner, after](assets/gallery/candlelight-after.webp) |

**19 · Night market vendor**  Less glare on the forehead reveals smile lines around the eyes. The lights behind the stall stay bright.

| Before | After |
| :---: | :---: |
| ![Night market vendor, before](assets/gallery/vendor-before.webp) | ![Night market vendor, after](assets/gallery/vendor-after.webp) |

**20 · At the desk after dark**  Follow the lamp on the right to the warm reflections on the glasses and ear. The face is darker, but the eyes remain clear.

| Before | After |
| :---: | :---: |
| ![At the desk after dark, before](assets/gallery/desklamp-before.webp) | ![At the desk after dark, after](assets/gallery/desklamp-after.webp) |

**21 · Neon street**  Almost every silver strand glows in the original. The edit concentrates the blue light on the edges of the hair and the jacket hardware.

| Before | After |
| :---: | :---: |
| ![Neon street, before](assets/gallery/neon-before.webp) | ![Neon street, after](assets/gallery/neon-after.webp) |

</details>

<a name="旅行与街拍"></a>

### Travel and street photography

**Everyday prompt** · Zoom out and check where the light falls. Did the hands or feet move?

**22 · Afternoon at the piano**  The face and white dress brighten. Compare the patches of light across the keys and music stand.

| Before | After |
| :---: | :---: |
| ![Afternoon at the piano, before](assets/gallery/keys-before.webp) | ![Afternoon at the piano, after](assets/gallery/keys-after.webp) |

<details>
<summary>Show 4 more · Laundromat, A parasol on the bridge, Milan arcade, Hailing a cab in New York</summary>

**23 · Laundromat**  Follow the light from the red headband to the sleeve and denim strap. Check the hand resting against the washer, too.

| Before | After |
| :---: | :---: |
| ![Laundromat, before](assets/gallery/laundry-before.webp) | ![Laundromat, after](assets/gallery/laundry-after.webp) |

**24 · A parasol on the bridge**  Dappled light appears on the yellow dress. Check the framing against the parasol rim, the hand on the railing and the toes.

| Before | After |
| :---: | :---: |
| ![A parasol on the bridge, before](assets/gallery/bridge-before.webp) | ![A parasol on the bridge, after](assets/gallery/bridge-after.webp) |

**25 · Milan arcade**  Compare the white suit in the shade. The stride and the position of the handbag stay consistent.

| Before | After |
| :---: | :---: |
| ![Milan arcade, before](assets/gallery/milan-before.webp) | ![Milan arcade, after](assets/gallery/milan-after.webp) |

**26 · Hailing a cab in New York**  Look down from the leather jacket to the street. Reflections stretch across the pavement, and the rain streaks are less visible.

| Before | After |
| :---: | :---: |
| ![Hailing a cab in New York, before](assets/gallery/taxi-before.webp) | ![Hailing a cab in New York, after](assets/gallery/taxi-after.webp) |

</details>

<a name="角色摄影"></a>

### Cosplay

**Everyday prompt** · These start with photographic images. Use the costume and props to judge the lighting.

**27 · Laurel goddess**  Sunlight filters through the leaves onto the shoulder and dark curls. Gold, petals and skin each catch it differently.

| Before | After |
| :---: | :---: |
| ![Laurel goddess, before](assets/gallery/laurel-before.webp) | ![Laurel goddess, after](assets/gallery/laurel-after.webp) |

<details>
<summary>Show 4 more · Mechanic at a convention, Astrologer, Archer among ginkgo trees, Red-haired watchmaker</summary>

**28 · Mechanic at a convention**  Compare the bright edge of the wrench with the leather apron. Notice that the edit also redraws some of the folds.

| Before | After |
| :---: | :---: |
| ![Mechanic at a convention, before](assets/gallery/mechanic-before.webp) | ![Mechanic at a convention, after](assets/gallery/mechanic-after.webp) |

**29 · Astrologer**  Watch the base of the glass sphere and the fingers holding it. The reflected light gets warmer while the cloak stays deep blue.

| Before | After |
| :---: | :---: |
| ![Astrologer, before](assets/gallery/stars-before.webp) | ![Astrologer, after](assets/gallery/stars-after.webp) |

**30 · Archer among ginkgo trees**  The biggest change is in the background. The trees and leaves soften, and the bow and boots remain in frame.

| Before | After |
| :---: | :---: |
| ![Archer among ginkgo trees, before](assets/gallery/archer-before.webp) | ![Archer among ginkgo trees, after](assets/gallery/archer-after.webp) |

**31 · Red-haired watchmaker**  The cheeks and curls look warmer. Zoom in to compare the reflections on the monocle, pocket watch and velvet cuff.

| Before | After |
| :---: | :---: |
| ![Red-haired watchmaker, before](assets/gallery/timekeeper-before.webp) | ![Red-haired watchmaker, after](assets/gallery/timekeeper-after.webp) |

</details>

<a name="合照与纪实"></a>

### Couples and documentary portraits

**Everyday prompt** · Check both expressions in a shared frame. When someone holds an object, look at where the fingers touch it.

**32 · Seaside music festival**  Look at the sunset on the left, then at the sunglasses. A thin orange horizon appears in the lenses, and both faces pick up warmer light.

| Before | After |
| :---: | :---: |
| ![Seaside music festival, before](assets/gallery/festival-before.webp) | ![Seaside music festival, after](assets/gallery/festival-after.webp) |

<details>
<summary>Show 4 more · Taipei night market, Violin workshop, Watch repair shop, Pottery studio</summary>

**33 · Taipei night market**  Compare the two smiles and the reflections in the glasses. Zoom in to check the fingers around the tea cup.

| Before | After |
| :---: | :---: |
| ![Taipei night market, before](assets/gallery/night-market-before.webp) | ![Taipei night market, after](assets/gallery/night-market-after.webp) |

**34 · Violin workshop**  The desk lamp casts warm light across the maker’s cheek, shoulder and unfinished violin.

| Before | After |
| :---: | :---: |
| ![Violin workshop, before](assets/gallery/violin-before.webp) | ![Violin workshop, after](assets/gallery/violin-after.webp) |

**35 · Watch repair shop**  Follow the lamp on the left to the glasses and hands. The watchmaker still looks toward the customer on the right.

| Before | After |
| :---: | :---: |
| ![Watch repair shop, before](assets/gallery/watchmaker-before.webp) | ![Watch repair shop, after](assets/gallery/watchmaker-after.webp) |

**36 · Pottery studio**  Clay on the hands and the rim of the bowl stay clear. The shoulder on the left brightens slightly, and the smile lines remain.

| Before | After |
| :---: | :---: |
| ![Pottery studio, before](assets/gallery/pottery-before.webp) | ![Pottery studio, after](assets/gallery/pottery-after.webp) |

</details>

[Back to gallery](#gallery) · [Install the skill](#install)

<a name="选片方法"></a>

## Choosing a version

Check identity, apparent age, pose and framing first. Then ask two separate questions. Does it look like a photo taken in that setting? Which image would you keep? If the answers differ, compare both again. You can also request a phone snapshot or a direct-flash CCD look.

[Core instructions](SKILL.md) are in English. The detailed guides below are in Chinese.

- [Full workflow](references/workflow.md) · [Camera styles](references/camera.md) · [Local edits](references/edits.md)
- [Selection rules and JSON example](references/review.md) · [Visual perception research and limitations](references/evidence.md)

The optional selection script uses the Python 3 standard library. It reads your ratings and does not inspect photos. Prepare `ratings.json` using the example above, then run this from the repository root.

```sh
python3 scripts/select_version.py < ratings.json
```

This skill helps improve how a portrait looks. It cannot verify whether a photo is authentic. Check how your chosen image editor handles uploaded images before using it.

## License

[MIT](LICENSE) covers the material released in this repository. Third-party references retain their respective licenses.
