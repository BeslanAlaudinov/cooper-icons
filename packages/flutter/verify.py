"""Compare every Dart icon and weight with the SVG exporter after building."""
import shutil

from build import HERE
from verify_markup import verify

if __name__ == "__main__":
    dart = shutil.which("dart")
    if not dart:
        raise SystemExit("Add Flutter's bin directory to PATH.")
    verify([dart, "test/render.dart"], HERE, size=24, color="currentColor")
