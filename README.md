# Chet G.P. Tee

**An open character by EzEqEi.** Make and sell your own work with Chet. No advance permission or credit required. [Read the usage terms](USAGE.md).

[**Download the creator kit**](https://github.com/ethanji/chet-g-p-tee-kit/releases/latest/download/chet-kit.zip) · [Face sheet](assets/sheets/chet-face-sheet.png) · [Face and body](assets/sheets/chet-face-and-body-sheet.png) · [Production guide](docs/recipe.md)

<img src="assets/v02/identity-portrait.png" alt="Chet G.P. Tee in graphite and silver with his cheek microphone" width="440">

Chet can talk you through any problem. Sometimes he gets halfway through the explanation before realizing he caused it. Give him a moment to notice. One raised eyebrow usually does the trick.

## Make your first shot

1. Download the ZIP, extract it and open **index.html** in a browser. The gallery and prompt builder run offline.
2. Pick a costume and framing. Save the suggested PNG and attach it to your image tool with the prompt. For a quick test, try the [face sheet](assets/sheets/chet-face-sheet.png) with this scene.

> A medium close shot of Chet G.P. Tee in his graphite jacket at an empty railway station at dawn. He proudly lowers a tiny screwdriver. Behind him every clock has stopped. He checks his watch, then raises one eyebrow. Keep his eyes gray-green and his single microphone on his right cheek, on the viewer’s left.

3. Compare the result to the [original portrait](assets/v02/identity-portrait.png) and [head angles](assets/v02/head-angles.png). If the face changes, correct the still before making a video.

## Choose your references

| For | Use |
| --- | --- |
| One image input | [Face sheet](assets/sheets/chet-face-sheet.png) or [full reference sheet](assets/sheets/chet-face-and-body-sheet.png) |
| Profile or close-up | [Portrait](assets/v02/identity-portrait.png) and [angles](assets/v02/head-angles.png) |
| Staging | [Body turnaround](assets/v02/body-turnaround.png), [gestures](assets/v02/gesture-sheet.png) and [expressions](assets/v02/expression-sheet.png) |
| A different costume | [Cobalt suit](looks/i-am-therefore-what/chet-blue-fullbody.png) for wardrobe, with the original face |
| A singing pilot | [Example shot book](examples/book.json), [two-line lyric](examples/lyric.txt) and [performance guide](docs/performance.md) |
| Automating a workflow | [Character JSON](canon/chet.json) and [image checksums](manifest.json) |

## Optional command line

Run from the extracted folder with Python 3.9 or later. No packages or API keys are needed.

```sh
python3 tools/character.py verify
python3 tools/character.py prompt --look cobalt --framing close --scene "Chet listens for the station clock to start again"
```

The tools prepare prompts and check files. Bring your own image or video generator, music and voice. The [recipe](docs/recipe.md) includes an optional starting point for the [Claudia toolkit](https://claudia.gallery/kit/).

[Launch posts and suggested images](ANNOUNCEMENT.md)

## Origins and permissions

EzEqEi created Chet for *Test the Machine*. The cobalt outfit comes from *I Am, Therefore What?* These AI-generated references use the v02 design. The [continuity guide](docs/continuity.md) describes how to stay on model.

Chet’s [character and image permissions](USAGE.md) follow the approach of [Claudia by anabology](https://claudia.gallery/use/). The [MIT license](LICENSE) covers the software. Existing music and videos are excluded. This independent project has no affiliation with OpenAI or the Claudia project.
