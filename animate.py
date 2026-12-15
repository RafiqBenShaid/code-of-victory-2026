"""Build the motion poster and the GitHub preview. No input artwork is needed."""
import argparse
from contextlib import contextmanager
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil
import subprocess
import sys

from PIL import Image

from motion import Film
import music


WIDTH, HEIGHT = 1080, 1440
FPS = 30
DURATION = music.DURATION
FRAMES = DURATION * FPS
HERE = Path(__file__).resolve().parent


@contextmanager
def gstreamer(target, score):
    """Feed raw Cairo frames to an H.264 encoder with exact timestamps."""
    import gi
    gi.require_version("Gst", "1.0")
    from gi.repository import Gst

    Gst.init(None)
    pipeline = Gst.parse_launch(
        'appsrc name=src format=time block=true max-bytes=16777216 ! '
        f'video/x-raw,format=BGRx,width={WIDTH},height={HEIGHT},framerate={FPS}/1 ! '
        'videoconvert ! video/x-raw,format=I420,colorimetry=bt709 ! '
        'x264enc pass=quant quantizer=19 speed-preset=fast psy-tune=grain key-int-max=360 threads=4 ! '
        'video/x-h264,profile=high ! h264parse ! queue ! mux. '
        'filesrc name=score ! wavparse ! audioconvert ! '
        'voaacenc bitrate=160000 ! aacparse ! '
        'queue max-size-buffers=0 max-size-bytes=0 max-size-time=0 ! mux. '
        'mp4mux name=mux faststart=true ! filesink name=file'
    )
    pipeline.get_by_name("score").set_property("location", str(score))
    pipeline.get_by_name("file").set_property("location", str(target))
    source = pipeline.get_by_name("src")

    def send(frame, data):
        packet = Gst.Buffer.new_allocate(None, len(data), None)
        packet.fill(0, data)
        packet.pts = frame * Gst.SECOND // FPS
        packet.duration = (frame + 1) * Gst.SECOND // FPS - packet.pts
        if source.emit("push-buffer", packet) != Gst.FlowReturn.OK:
            raise RuntimeError("The video encoder stopped accepting frames.")

    pipeline.set_state(Gst.State.PLAYING)
    try:
        yield send
        source.emit("end-of-stream")
        result = pipeline.get_bus().timed_pop_filtered(
            120 * Gst.SECOND, Gst.MessageType.EOS | Gst.MessageType.ERROR)
        if not result:
            raise RuntimeError("Timed out while finishing MP4.")
        if result.type == Gst.MessageType.ERROR:
            raise RuntimeError(result.parse_error())
    finally:
        pipeline.set_state(Gst.State.NULL)


@contextmanager
def ffmpeg(target, score):
    """Alternative encoder for systems with the FFmpeg command installed."""
    command = [
        "ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pixel_format",
        "bgra", "-video_size", f"{WIDTH}x{HEIGHT}", "-framerate", str(FPS), "-i", "-",
        "-i", str(score), "-c:a", "aac", "-b:a", "160k",
        "-c:v", "libx264", "-qp", "19", "-tune", "grain", "-g", "360", "-pix_fmt", "yuv420p", "-movflags",
        "+faststart", str(target)
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        try:
            yield lambda _, data: process.stdin.write(data)
        finally:
            process.stdin.close()
        if process.wait():
            raise RuntimeError("FFmpeg failed to encode the video.")


class Preview:
    """A global palette avoids colour changes between frames."""
    def __init__(self):
        self.images = []
        self.durations = []
        self.palette = None

    def add(self, data):
        image = Image.frombytes("RGB", (WIDTH, HEIGHT), data, "raw", "BGRX")
        small = image.resize((600, 800), Image.Resampling.LANCZOS)
        if self.palette is None:
            # Reserve silver, blue and amber specifically for the club mark.
            self.palette = small.quantize(colors=241)
            values = self.palette.getpalette()[:241 * 3]
            for shade in range(45, 239, 18):
                values.extend((shade, shade, shade + 9))
            values.extend((24, 21, 53, 60, 59, 64, 251, 186, 57, 255, 255, 250))
            self.palette.putpalette(values)
        indexed = small.quantize(palette=self.palette, dither=Image.Dither.NONE)
        self.images.append(indexed)
        # 15 fps with exact centisecond durations on the GIF clock.
        self.durations.append([70, 60, 70][(len(self.images) - 1) % 3])

    def save(self, path):
        self.images[0].save(path, save_all=True, append_images=self.images[1:],
                            loop=0, duration=self.durations, disposal=1, optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE / "output")
    parser.add_argument("--encoder", choices=("ffmpeg", "gstreamer"),
                        default="ffmpeg" if shutil.which("ffmpeg") else "gstreamer")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    encode = ffmpeg if args.encoder == "ffmpeg" else gstreamer
    animation = Film(WIDTH)
    preview = Preview()
    with TemporaryDirectory() as tmp:
        score = Path(tmp) / "sixteen.wav"
        music.write(score)
        with encode(args.out / "Victory-Day-2026.mp4", score) as send:
            # Exclude the repeated final frame. The first frame follows it seamlessly.
            for frame in range(FRAMES):
                surface = animation.at(frame / FRAMES)
                data = bytes(surface.get_data())
                if sys.byteorder == "big":
                    import numpy as np
                    data = np.frombuffer(data, dtype="uint32").byteswap().tobytes()
                send(frame, data)
                if frame % 2 == 0:
                    preview.add(data)
                if frame % FPS == 0:
                    print(f"Drawing frame {frame + 1} of {FRAMES}", flush=True)
    preview.save(args.out / "motion.gif")
    print("Saved the MP4 and GIF.")


if __name__ == "__main__":
    main()
