# Walkme

A single-page web app that tells you the history of the buildings around you as you walk. It works wherever Wikipedia has articles about nearby places.

## Run it

Phones only share location with pages on an `https` address, so host `index.html` on any static host. There is no build step.

With GitHub Pages: Settings > Pages > Deploy from a branch > `main`, `/ (root)`. Then open the address it gives you on your phone, tap **Start walk** and allow location. That tap also turns the sound on.

Keep the page open and the screen on while walking.

## Features

- Tells you the weather at the start, and speaks up if rain, strong gusts, sunset or another change is due in the next 45 minutes
- Opens with a welcome and a random sentence about your area and town
- Shows the nearest building's story, with its date and listed status where recorded
- Keeps to places with some history, and points you to the nearest one when nothing is close
- Explains why each place matters. The summaries for the recorded towns are in `voice/why.json`, written by Claude from each place's Wikipedia article. Elsewhere, the app picks the most telling lines from the article
- Says whether the building is on your left, on your right, ahead or behind
- Reads the welcome and stories aloud. Phones block sound until the page is tapped, which the **Start walk** button takes care of
- Natural voices, Heart (American, the default) and Emma (British), for the towns in `tools/areas.json`. Elsewhere, or if you prefer, it uses the voices on your phone. The pace can be changed
- **Camera** view that labels the historic places you are facing, using position and compass. It does not recognise the picture; you can send the view to Claude for that
- **Ask Claude** button that opens a Claude chat with a question about the building beside you (no API key; uses your own Claude account)
- **Fun** switch: guess-the-century questions, jokes matched to the type of building, things to spot between stories. Jokes are left out beside graves, memorials and sad stories
- Lists nearby buildings, and lets you explore another town by name
- Includes a demo walk in York that needs no GPS

## Services used

| Service | Used for |
| --- | --- |
| Wikipedia | Stories and photos (text is CC BY-SA) |
| Wikidata | Extra listed buildings |
| OpenStreetMap | Map tiles (© OpenStreetMap contributors) |
| Nominatim | Town search, and the address you are passing |
| Open-Meteo | Weather (CC BY 4.0, free for non-commercial use) |
| Leaflet, from cdnjs | Map display |
| Google Fonts | Typeface |

Your position is sent to Wikipedia, Wikidata and Nominatim to look up nearby places, to Open-Meteo for the weather, and to Claude if you press Ask Claude, and OpenStreetMap sees which map area you view. The app has no server of its own.

## Voice recordings

The clips in `voice/` are AI-generated with [Kokoro](https://github.com/hexgrad/kokoro) (Apache 2.0), one per phrase. The stories come from Wikipedia, so those recordings are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

To add a town, add a line to `tools/areas.json` and push. A GitHub Action collects its stories, records any new phrases and commits them. The wording is kept in `voice/stories.json`, so what you read matches what you hear.

## Status

Tested mainly with simulated GPS and sample data, with early use on a real walk. The Wikidata lookup has not been tested against the live service.
