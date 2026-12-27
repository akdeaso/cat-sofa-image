# The Shadow Did the Sofa. I Was Sitting Right Here.

[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/akdeaso/cat-sofa-image/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/akdeaso/cat-sofa-image/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

Entry for the [make.fun](https://make.fun) bounty
[One Image: The Cat Who Definitely Didn't Touch the Sofa](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a):
one picture, no captions, no panels.

## The image

An orange tabby sits beside a teal sofa wearing a face of complete
innocence, paws neatly together, eyes wide at the camera. The cushion
beside it is shredded open with stuffing spilling to the floor, one
cushion toppled, fur tufts on the rug. And on the wall behind, the
cat's own giant shadow rears up and rakes both claws through the
sofa — the second actor confessing at frame scale while the first
denies everything. The denial and the evidence are both readable at
thumbnail size, which is where the joke has to land.

## How it works

`main.py` (Python standard library only) validates `entry.png`
(whole PNG including its closing IEND chunk, at most 1024x1024,
at most 1 MiB; the shipped image is 1024x1024) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to `/output/entry.png`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
ls -l /tmp/out/entry.png
```

## License

MIT, see `LICENSE`.
