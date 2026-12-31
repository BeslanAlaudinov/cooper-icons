import 'package:flutter/widgets.dart';
import 'package:flutter_svg/flutter_svg.dart';

import 'src/data.dart';
export 'src/data.dart' show CooperIconData, CooperIcons, CooperVariant;

/// Displays a Cooper icon using the ambient [IconTheme].
class CooperIcon extends StatelessWidget {
  const CooperIcon(
    this.icon, {
    super.key,
    this.variant = CooperVariant.outline,
    this.size,
    this.color,
    this.weight = 1.5,
    this.semanticLabel,
  }) : assert(size == null || size >= 0);

  final CooperIconData icon;
  final CooperVariant variant;
  final double? size;
  final Color? color;
  final double weight;
  final String? semanticLabel;

  @override
  Widget build(BuildContext context) {
    final theme = IconTheme.of(context);
    final dimension = size ?? theme.size ?? 24;
    final tint = color ?? theme.color ?? const Color(0xff18181b);
    final opacity = theme.opacity ?? 1;
    return SvgPicture.string(
      icon.toSvg(variant: variant, weight: weight),
      width: dimension,
      height: dimension,
      colorFilter: ColorFilter.mode(
        opacity == 1 ? tint : tint.withValues(alpha: tint.a * opacity),
        BlendMode.srcIn,
      ),
      semanticsLabel: semanticLabel,
      excludeFromSemantics: semanticLabel == null,
    );
  }
}
