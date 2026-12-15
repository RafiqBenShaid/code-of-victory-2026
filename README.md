# পাহাড়ে বিজয়ের আলো

**Victory Day · 16 December 2026 · Rangamati Science and Technology University**  
Code of Victory Poster Design Contest · CSE Computer Club, RMSTU

[![The map on the 1971 flag fades into today's flag above the RMSTU Victory Monument. Two freedom fighters stand in the foreground.](output/motion.gif)](output/Victory-Day-2026.mp4)

[Final poster · 3600 × 4800 JPEG](output/Victory-Day-2026.jpg) · [Film with music · 12 s MP4](output/Victory-Day-2026.mp4) · [Vector print · 12 × 16 inch PDF](output/Victory-Day-2026.pdf)

## সকল শহিদ ও বীর মুক্তিযোদ্ধার প্রতি বিনম্র শ্রদ্ধা

রাঙামাটির পাহাড়ে সূর্য উঠছে। কাপ্তাই হ্রদের ওপরে ঝুলন্ত সেতু, সামনে আমাদের ক্যাম্পাসের বিজয় স্মৃতিস্তম্ভ। দুই বীর মুক্তিযোদ্ধার দৃষ্টি অনুসরণ করলে দেখা যায় একাত্তরের পতাকা। বাতাসে তার সোনালি মানচিত্র ধীরে মিলিয়ে যায়। ফুটে ওঠে আজকের পতাকা।

The print shows the present-day flag. The film begins with the map-bearing flag of 1971. The two symbolic portraits, campus monument and landscape bring the memory of victory into present-day Rangamati. The 16 woven flowers along the lower edge light up one by one over 16 beats of original music.

## Join the tribute

Download and extract the repository, then open [index.html](index.html) in a browser. All media are local. The preview above is silent.

- **ফুল দিন** or tap the poster to lay a flower on the memorial steps.
- **৫৫ রশ্মি** opens the year reader. Drag across the sunrise, move the slider or press the arrow keys. Escape returns to the poster.
- **গল্প** tells the stories behind the flag, lake and rays. Download the three illustrated keepsakes there.
- **সুর** turns the music on or off. The film starts muted and respects reduced motion preferences.

[![Three original souvenir illustrations of the 1971 flag, the hanging bridge over Kaptai Lake and 55 encoded rays](output/keepsakes.jpg)](output/keepsakes.jpg)

## A year in every ray

The monument bears the year 1971. From left to right, the 55 sunrays encode the years 1972 through 2026. Read each ray from the sun outward. A bar is **1** and a dot is **0**. The final ray reads `11111101010`, or 2026.

Run `python3 decode.py` with Pillow installed to recover all 605 marks from the pixels of the final JPEG. The decoder measures ink contrast on either side of each mark. The browser uses these measurements from [rays.js](output/rays.js) to reconstruct the selected year.

## Rebuild the artwork

Python 3.11 or newer and Cairo are required. The Debian or Ubuntu build packages for Pycairo include `libcairo2-dev`, `pkg-config`, `python3-dev` and `build-essential`. Run these commands in the repository folder.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 poster.py
python3 decode.py
python3 keepsakes.py
```

The JPEG has seeded paper grain at 300 dpi. The PDF draws the same geometry as clean vector paths. To regenerate the film, GIF and single-file offline edition, install FFmpeg with libx264 and AAC support, then run the following commands.

```sh
python3 animate.py
python3 share.py
```

The included film was rendered with `python3 animate.py --encoder gstreamer` using PyGObject and GStreamer with appsrc, videoconvert, x264enc, h264parse, wavparse, audioconvert, voaacenc, aacparse and mp4mux. The MP4 has 360 frames at 1080 × 1440 and 30 fps. The GIF has 180 frames at 600 × 800. The share script creates `Victory-Day-Interactive.html` one directory above the project.

## How it was drawn

| Source | Contribution |
| --- | --- |
| [poster.py](poster.py), [ink.py](ink.py), [printmaking.py](printmaking.py) | Composition, Cairo drawing tools and procedural paper grain |
| [title.py](title.py), [typecase.py](typecase.py), [weave.py](weave.py) | Hand-built Bengali headline, shaped labels and the stepped floral border |
| [tribute.py](tribute.py), [garland.py](garland.py) | Two freedom fighters, a red ribbon, the victory sign, lilies and wreath |
| [lake.py](lake.py), [campus.py](campus.py) | Layered hills, hanging bridge, boats and the brickwork of the campus monument |
| [dawn.py](dawn.py), [decode.py](decode.py) | Binary rays and their independent pixel reader |
| [memory.py](memory.py), [wind.py](wind.py) | Simplified historical map, disc and shading projected onto moving cloth |
| [motion.py](motion.py), [animate.py](animate.py), [music.py](music.py) | Moving birds, water, petals, film encoding and a synthesized flute, strings and drum |
| [keepsakes.py](keepsakes.py), [share.py](share.py) | Three souvenir illustrations and offline packaging |

The supplied campus and lake photographs guided the drawing. The supplied RMSTU and CSE Computer Club logos were converted to vector paths in [crests.json](crests.json) and [emblems.py](emblems.py). The renderer needs no source photographs, downloaded artwork or recorded music. The bundled typefaces include their [GNU FreeSerif](fonts/FreeSerif-LICENSE.txt) and [Lato](fonts/Lato-LICENSE.txt) notices.

## Visual references

The hand-lettered title draws on the [poster tradition of 1971](https://www.historyforpeace.pw/post/the-lasting-impact-of-collectible-ephemera). Banglapedia's accounts of the [national flag](https://en.banglapedia.org/index.php?lang=en&title=National_Flag) and [first postage stamps](https://en.banglapedia.org/index.php/Stamps,_Postal) inspired the flag transition and souvenir series. The silhouette was sketched using [geographic reference points](https://github.com/johan/world.geo.json/blob/master/countries/BGD.geo.json).

The original border takes inspiration from [flowers and waves in hill weaving](https://bangla.bdnews24.com/lifestyle/protibedon/472bcada1ecf). The lake scene includes a small interpretation of [Rangamati’s hanging bridge](https://www.dhakatribune.com/bangladesh/nation/362330/rangamati-s-iconic-hanging-bridge-awaits-the).
