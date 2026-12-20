# Faceless story shorts: style guide

This guide comes from 23 videos in the Drive folder "Faceless", all watched, transcribed and measured.
They are English mythology shorts (Ramayana and Mahabharata), 58–75 s long, 1080x1920, 30 fps.
They were posted on Instagram from Nov 14 to Nov 21 2026.

## 1. Story shape (every video follows it)

| Time | Beat | Example |
|---|---|---|
| 0–3 s | **Hook**: one shocking line, usually "Did you know…" or a paradox | "The most dangerous person in the Ramayan never lifted a weapon." |
| 3–10 s | **Who and where**: one or two plain sentences that set the scene | "Ayodhya is celebrating. Rama will be crowned tomorrow." |
| 10–45 s | **Story**: 6–10 short sentences, each one picture, with a small turn every ~8 s | Manthara asks a question, Kaikeyi's smile gets smaller… |
| 45–55 s | **Twist or lesson**: the line people quote | "That is how poison works. Not one big lie. Just small doubts…" |
| 55–65 s | **Question to the viewer, then the next part** | "Noble sacrifice or silent failure? Comment your answer. Part 2 tomorrow: Shakuni." |

Rules seen in all 23:
- **One character per video**, often a side character (Manthara, Urmila, Sampati, Maricha, Amba). People don't know their story, which makes them curious.
- **The title promise is a contradiction**: "never lifted a weapon", "had no wings", "never sat on the throne", "knew it was a trick and still said yes".
- **They end on a two-sided question** (virtue or flaw, villain or avenger, fate or choice), so viewers argue in the comments.
- **"Part 2 tomorrow: <name>"** links two videos (Gandhari → Shakuni, Abhimanyu → Jayadratha). This brings people back the next day.
- **Sentences are short**: 6–12 words, present tense ("Kaikeyi laughs…").
- **Narration is fast**: 190 words a minute on average (range 130–246). There are no pauses longer than half a second.

## 2. Pictures

- **Style**: 2D anime and painterly look (cel shading, soft gradients), warm gold and maroon, dark palace or forest settings, rim light from lamps.
- **Characters stay the same across shots** (same clothes, jewellery and face), so an image tool needs a fixed character description.
- **Faces are big**: mostly medium close-ups and two-shots. Wide establishing shots are rare, about 1 in 6.
- **Motion is small**: each still is lightly animated (mouth, eyes, hair, cloth, flames), as in image-to-video AI. The camera barely moves; there are no fast zooms.
- **Speech bubbles** (white, comic style) appear for spoken lines, e.g. "Why are you happy?" or "Where will that leave you?".
- **Object inserts** add drama: a gold goblet, beads falling, a gift box thrown down.

## 3. Editing

- **About one cut every 4 seconds**: 13–15 cuts per 60 s (ffmpeg scene detection, threshold 0.25). Each sentence gets its own picture.
- Plain hard cuts, with no transitions, flashes or zoom punches.
- There is no intro, logo or end card. Story picture and voice start in the very first frame.

## 4. Captions (the most copyable part)

- **Two words at a time**, centred, about 47% down the screen, so they never cover the face.
- Heavy, rounded, ALL-CAPS sans serif (similar to Montserrat Black or Poppins ExtraBold), about 70 px on 1080 wide, with a thick black outline and soft shadow.
- **Karaoke highlight**: the word being spoken is **red (#E8302A)**, the other word is white. The highlight moves word by word with the voice.
- Captions follow the voice exactly. Each two-word chunk changes the moment its first word is spoken.

## 5. Sound

- One male English narrator, steady and serious, close-mic and dry (no echo). The voice carries the video.
- Low cinematic bed under the voice, with nothing loud.

## 6. Captions and hashtags as posted

On Instagram they used a short lower-case line plus four hashtags, e.g. "noble sacrifice or silent failure? #mahabharata #gandhari #mythology #history".

For new posts I wrote longer text (hook + two lines + question + 6 hashtags), because Facebook and YouTube search read it. See `posting/faceless_meta.json`.

## 7. How I'll make videos in this style myself (free tools we already have)

1. **Script**: follow section 1, 150–190 words, one character, a contradiction hook, a two-sided question, "Part 2: <name>".
2. **Voice**: F5-Hindi female for Hindi (in use), or another free voice that is dry and close-mic. Keep it at 0.95–1.0x speed, with no long pauses.
3. **Pictures**: one picture per sentence (13–15 per minute). Use our Google AI picture setup with a fixed character sheet for consistency, and add only light motion (slow 3–5% push-in or a small pan). Cut on sentence boundaries.
4. **Captions**: generate word times with faster-whisper (word_timestamps=True). Write ASS with two-word chunks, white text, the current word in red via `\c&H2A30E8&`, a 6 px black outline and a shadow, placed at y≈900 of 1920. `make_temple_reels.py` already renders ASS with libass, so this is a small change.
5. **End**: the question line plus "Part 2: <name>", with no end card.
6. **Checks before posting**: Whisper re-transcribe (no missing words), a contact sheet (faces not covered by captions), a cut count of 13–15 per minute, and length 58–75 s.

## 8. Notes on these 23 files

- `…ba20956b…3a.mp4` and `…ba20956b…3a (1).mp4` are the same video (identical size and content). I post it once.
- All 23 are already on Instagram (I matched them by story to the posts of Nov 14–21). None were on the Facebook Page. YouTube is checked when its daily API limit resets.
