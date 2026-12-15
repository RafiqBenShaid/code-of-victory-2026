"""Paths from the two supplied marks. The club's metallic fills use linear gradients."""
import json
from pathlib import Path

import ink
from ink import group, poly, line, gradient, path, box, circ

MARKS = json.loads(Path(__file__).with_name("crests.json").read_text())


def contours(shapes, colour):
    # Keep the counters of the Bangla and English letters open.
    with group():
        ink.ctx.set_fill_rule(ink.cairo.FILL_RULE_EVEN_ODD)
        path("".join(shapes), colour)


def university():
    for colour, shapes in MARKS["rmstu"].items():
        contours(shapes, colour)


def club():
    dark = "181535"
    steel = gradient(213, 310, 493, 310, "71717b", "bdbdc6", "fafaff", "bdbcc4", "707078")
    path("M119 313 L199 309 V270 L353 181 L509 270 V309 L592 313 "
         "L501 317 V418 L589 373 L502 423 V462 L353 547 L205 462 V423 L119 373 L206 418 V317 Z", "fffefa")
    path("M119 313 L199 309 V270 L353 181 L509 270 V309 L592 313 "
         "L501 317 V275 L353 191 L207 275 V317Z", dark)
    path("M119 373 L213 418 V457 L353 537 L494 457 V418 L589 373 "
         "L502 423 V462 L353 547 L205 462 V423Z", dark)
    path("M213 318 V279 L353 195 L493 279 V318Z", steel)
    path("M218 416 H488 V454 L353 533 L218 454Z", steel)
    path("M219 454 L353 527 L488 454 L353 533Z M214 279 L353 195 L492 279 L353 201Z", "51515d")
    box(269, 282, 168, 111, "3c3530")
    box(273, 286, 160, 102, "fbba39")
    path("M269 391 H437 L462 405 H244Z", "3b3b40")
    line([(245, 408), (461, 408)], "323237", 2)
    path("M352 202 Q346 219 354 236 Q360 252 354 269", None, "292832", 1.6)
    path("M273 386 L346 279 H361 L433 386Z", gradient(0, 278, 0, 386, "fffbd1", "fffefa", "d7d8df"))
    circ(351, 298, 6, "f2cf72")
    path("M333 297 L349 268 H358 L370 297Z", "ece9ea")
    box(346, 276, 14, 2.6, "cbb893")
    contours(MARKS["club"], gradient(328, 323, 391, 373, "674320", "967853", "4a361f"))
    with group(2, 3):
        contours(MARKS["monogram"], "95929f")
    contours(MARKS["monogram"], dark)


def draw():
    # Both marks sit on the same optical centreline, with the event host on the left.
    with group(132, 87, sx=0.332):
        with group(-354, -364):
            club()
    with group(1068, 87, sx=0.202):
        with group(-443.5, -326.5):
            university()
