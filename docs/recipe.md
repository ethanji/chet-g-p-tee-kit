# From portrait to a singing shot

Try **Half Past Three**, a short scene about a well-meaning repairman who stops a railway. The [shot book](../examples/book.json) and [lyric](../examples/lyric.txt) are yours to adapt.

## 1. Establish the face

Attach the [portrait](../assets/v02/identity-portrait.png) and [head angles](../assets/v02/head-angles.png). If your tool accepts one image, use the [face sheet](../assets/sheets/chet-face-sheet.png). For a head-to-toe shot, switch to the [combined sheet](../assets/sheets/chet-face-and-body-sheet.png).

Start with the station prompt in the [README](../README.md). Compare the hairline, jaw, eyebrows and nose at three-quarter view. His microphone belongs on his right cheek. The jacket pin sits on his left. In a frontal shot they appear on the viewer’s left and right respectively. Avoid mirroring a take.

## 2. Give him something to do

Start with the tool still in his hand. On the first line, he proudly lifts it toward the camera. On the second, he looks down the platform and realizes the trains have stopped. Let his hand drop in the silence. A slow push toward his face makes the change of expression easier to see.

For a silent version, keep his lips at rest. For singing, record the [two lines](../examples/lyric.txt) yourself or use a voice you have permission to use. Time the actions to that recording. Supply the vocal excerpt to a model that supports audio guidance. A text prompt alone cannot guarantee synchronization.

## 3. Check one take

Compare the first, middle and final frames with the portrait. Play at normal speed and again slowly. Watch for a second microphone, changes to the eyes during a blink and drift in the hair part. Check the closed lips on “past” and “me.” Leave room after the last syllable for his reaction. Keep the original recording at its own speed. See the [performance notes](performance.md).

## Optional Claudia toolkit example

Install the [upstream kit](https://claudia.gallery/kit/) separately following its instructions. Keep this kit’s folder structure intact. From the upstream installation, set the path to your extracted Chet kit and inspect the still request.

```sh
CHET="/absolute/path/to/chet-kit"
python -m claudia_kit frames list "$CHET/examples/book.json"
python -m claudia_kit frames make "$CHET/examples/book.json" C1 --dry-run --max-usd 1
```

The example selects Chet’s face sheet, classic wardrobe and two lyric lines. For your own project, replace the example lyric, put your song and stems in examples/audio using the names in the book and check the line IDs after timing. A first frame you make yourself belongs at examples/frames/C1.png.

Read any generated provider prompt before sending it. Some upstream templates still use feminine pronouns. Check character descriptions, inputs and cost before starting a paid run. Keep `--dry-run` in the command to avoid submitting a request. This example includes no audio, voice model, service account or paid output. For a duet, test each singer separately and check who sings during overlapping lines.
