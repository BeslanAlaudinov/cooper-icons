import 'dart:io';
import 'package:cooper_icons/src/data.dart';
import 'catalog.g.dart';

Future<void> main() async {
  for (final entry in icons.entries) {
    for (final variant in CooperVariant.values) {
      for (var w = 140; w <= 200; w += 5) {
        final svg = entry.value.toSvg(variant: variant, weight: w / 100);
        stdout.writeln('${entry.key} $svg');
      }
    }
    await stdout.flush();
  }
}
