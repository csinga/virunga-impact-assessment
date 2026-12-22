# Terrain and habitat in Virunga

Albertine Rift, DR Congo · 2000 to 2010

Where could proposed oil infrastructure in Block V overlap sensitive landscapes around Lake Edward?

I contributed land cover, elevation and forest change mapping to an environmental assessment near Virunga National Park. I used Landsat and SRTM data to examine slopes, drainage, savanna, wetlands, forests and settled areas. The maps establish the landscape context for reviewing possible impacts. They cannot attribute existing change to a proposed development.

[![Relief, settlements and protected areas near Lake Edward](https://csinga.github.io/previews/virunga-1.jpg)](https://csinga.github.io/media/virunga-1.jpg)

[Portfolio study](https://csinga.github.io/projects/virunga/) · [Plate 1](https://csinga.github.io/media/virunga-1.jpg) · [Plate 2](https://csinga.github.io/media/okapi-4.jpg) · [Plate 3](https://csinga.github.io/media/okapi-2.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

A hectare can have several reasons for review. The example has five flags on three hectares.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python screen.py
python screen.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](screen.py) · [Tests](test_screen.py)

## How it works

Overlay a binary project footprint, habitat classes, percent slope and an observed loss flag on a shared equal-area grid. Retain separate reasons for review and compute the union of flagged cells once. A null on any layer inside the footprint contributes to the unknown area.

## Interpretation and limits

The thresholds are scenario inputs. This screening tool cannot replace consultation, species surveys or an environmental impact assessment. Historical loss is a contextual variable.

Author · Cedric Singa
