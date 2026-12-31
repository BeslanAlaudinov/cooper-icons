import 'package:cooper_icons/cooper_icons.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:flutter_test/flutter_test.dart';

import 'catalog.g.dart';

void main() {
  test('weight limits, dot sizes and shared shapes', () {
    const home = CooperIcons.home;
    const dots = CooperIcons.gridDots;
    expect(home.toSvg(), home.toSvg(weight: 1.5));
    expect('stroke-width="1.5"'.allMatches(CooperIcons.bank.toSvg()).length, 5);
    expect(home.toSvg(weight: 0), home.toSvg(weight: 1.4));
    expect(home.toSvg(weight: 5), home.toSvg(weight: 2));
    expect(home.toSvg(weight: double.nan), home.toSvg());
    expect(home.toSvg(weight: 1.84), home.toSvg(weight: 1.85));
    expect(home.toSvg(variant: CooperVariant.bold, weight: 2),
        home.toSvg(variant: CooperVariant.bold));
    expect(dots.toSvg(weight: 2), isNot(dots.toSvg(weight: 1.4)));
    expect(dots.toSvg(weight: 2),
        dots.toSvg(variant: CooperVariant.bold, weight: 2));
  });

  testWidgets('inherits theme and labels meaningful artwork', (tester) async {
    const tint = Color(0xfffc5028);
    await tester.pumpWidget(const Directionality(
      textDirection: TextDirection.ltr,
      child: Center(
        child: IconTheme(
          data: IconThemeData(size: 36, color: tint),
          child: CooperIcon(CooperIcons.home, semanticLabel: 'Home'),
        ),
      ),
    ));
    await tester.pumpAndSettle();
    final finder = find.byType(SvgPicture);
    final svg = tester.widget<SvgPicture>(finder);
    expect(tester.getSize(finder), const Size.square(36));
    expect(svg.colorFilter, const ColorFilter.mode(tint, BlendMode.srcIn));
    expect(svg.semanticsLabel, 'Home');
    expect(svg.excludeFromSemantics, isFalse);
    await tester.pumpWidget(const Center(
      child: CooperIcon(CooperIcons.bookmark,
          size: 20, variant: CooperVariant.bold),
    ));
    await tester.pumpAndSettle();
    expect(tester.getSize(finder), const Size.square(20));
    expect(tester.widget<SvgPicture>(finder).excludeFromSemantics, isTrue);
  });

  test('every style decodes with flutter_svg', () async {
    for (final entry in icons.entries) {
      for (final variant in CooperVariant.values) {
        final source = entry.value.toSvg(variant: variant);
        final picture = await vg.loadPicture(SvgStringLoader(source), null);
        expect(picture.size, const Size.square(24), reason: entry.key);
        picture.picture.dispose();
      }
    }
  }, timeout: const Timeout(Duration(minutes: 3)));
}
