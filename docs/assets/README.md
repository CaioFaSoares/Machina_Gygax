# assets

| File | What it is |
| --- | --- |
| `machina-gygax-ascii.png` | The README wordmark, rendered from the supplied `<pre>` block at 2× (`1560 × 650`), displayed at `780 × 325` so it stays crisp on retina screens and does not wrap. |
| `machina-gygax-ascii.html` | The source of the render: the exact `<pre>` block, a black canvas and the `Courier New` 12 px / 1.17 line-height style. |

The PNG was produced with headless Chromium at `deviceScaleFactor: 2`, screenshotting the inline-block wrapper
around the `<pre>`. The raw `<pre>` is not in the README because GitHub may wrap or scale a block that wide;
the image is the stable render, the HTML is the editable source.

To regenerate after changing the art, open `machina-gygax-ascii.html` in a browser and screenshot the `#art`
element at 2×. Keep the display width at half the pixel width so the character cells stay aligned.
