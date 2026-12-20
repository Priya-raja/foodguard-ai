const palette = [
  ["#d7ba8f", "#513b2d", "CRUNCH", "cereal"],
  ["#b8c6b2", "#513c2f", "COCOA", "jar"],
  ["#f1c481", "#b74c20", "ORANGE", "bottle"],
  ["#d4c887", "#597046", "CLASSIC", "bag"],
  ["#dcc2a6", "#97402e", "NOODLES", "cup"],
  ["#b6c6b8", "#4b6652", "OAT & HONEY", "box"],
];
export function ProductArt({
  index,
  large = false,
}: {
  index: number;
  large?: boolean;
}) {
  const [bg, ink, label, shape] = palette[index];
  return (
    <div
      className={`product-art ${large ? "art-large" : ""}`}
      style={{ backgroundColor: bg }}
      aria-hidden="true"
    >
      <div className={`package package-${shape}`} style={{ color: ink }}>
        <span className="package-brand">foodguard / demo</span>
        <span className="package-rule" />
        <strong>{label}</strong>
        <span className="package-food">
          {["◉ ◌ ◉", "◒", "◐", "◓ ◓", "≋ ≋", "◉ ◉"][index]}
        </span>
        <span className="package-label">SYNTHETIC PRODUCT</span>
      </div>
      <span className="art-number">FG / 00{index + 1}</span>
    </div>
  );
}
