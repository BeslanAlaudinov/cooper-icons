part 'icons.g.dart';

/// The two Cooper drawing styles.
enum CooperVariant { outline, bold }

/// Artwork used by a CooperIcon. Choose a constant from [CooperIcons].
final class CooperIconData {
  const CooperIconData._(this._outline, [this._bold, this._radii]);

  final String _outline;
  final String? _bold;
  final List<List<num>>? _radii;

  static final _stroke = RegExp(r'stroke-width="([0-9.]+)"');
  static final _radius = RegExp(r' r="[0-9.]+"');

  /// Returns a 24 × 24 SVG. Inline SVGs inherit the current text color.
  String toSvg({
    CooperVariant variant = CooperVariant.outline,
    double weight = 1.7,
  }) {
    if (variant == CooperVariant.bold && _bold != null) return _bold;
    final step =
        weight.isFinite ? (weight.clamp(1.4, 2.0) * 20).round() - 28 : 6;
    if (step == 6) return _outline;

    final radii = _radii?[step];
    if (radii != null) {
      var index = 0;
      return _outline.replaceAllMapped(
          _radius, (_) => ' r="${radii[index++]}"');
    }
    return _outline.replaceAllMapped(_stroke, (match) {
      final original = double.parse(match[1]!);
      final adjusted = (original + (step - 6) / 20).toStringAsFixed(3);
      return 'stroke-width="$adjusted"';
    });
  }
}
