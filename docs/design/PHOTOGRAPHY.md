# FoodGuard illustrative photography

Generated with the built-in imagegen tool on 2026-12-20. No stock URLs, commercial packaging or third-party logos are used. These images are illustrations of fictional products, not evidence of actual ingredients. The interface labels the photography accordingly.

Assets: `frontend/public/images/food-001.webp` through `food-006.webp`, in canonical product order. Six 900 × 900 WebP assets, approximately 424 KB total, rendered with Next.js Image. Static export retains its existing `unoptimized` configuration; WebP files are optimized at preparation time without introducing a paid runtime service.

Final generation prompt:

> Use case: photorealistic-natural. Create one professional food photography contact sheet, exactly 3 columns by 2 rows, six square equal panels, no gutters, no text or lettering. Each panel has the same warm ivory background, overhead studio photography, soft daylight shadows, centered food fully contained with generous margins. Top left: ceramic bowl of chocolate wholegrain cereal with scattered cereal pieces. Top middle: open small bowl of creamy chocolate hazelnut spread with hazelnuts and cocoa alongside. Top right: clear glass of orange fruit drink with a sliced orange. Bottom left: ceramic bowl of golden potato chips with a small potato. Bottom middle: ceramic bowl of cooked instant chicken noodles, no vegetables or decorative garnishes. Bottom right: oat and honey biscuits beside a spoon of honey and oats. Premium editorial pantry photography, buttery yellow and sage palette, realistic delicious textures. No packaging, logos, people, cutlery across panels, added ingredient labels or UI. Image is a single atlas to crop into six separate website illustrations.

## Editorial spotlight cutout

`frontend/public/images/spread-editorial.webp`: alpha-transparent WebP derivative created with the built-in imagegen tool from the original chocolate spread photograph. Used in the homepage spotlight and the spread detail hero so the photography blends into the supplied cream surface without a rectangular backdrop. The square pantry photograph remains unchanged.

Final edit prompt:

> Use case: background-extraction. Edit the supplied original FoodGuard photograph for a website product spotlight. Preserve exactly the ceramic bowl, chocolate hazelnut spread swirl, hazelnuts, cocoa powder arrangement, overhead perspective, realistic materials and warm natural lighting. Remove the entire ivory tabletop background and the thin rectangular frame. Output a genuine transparent background with clean alpha edges and restrained soft translucent contact shadows around the food. Keep the entire bowl, nuts and cocoa within the frame, no cropping. No additions, logos, text or packaging. This cutout will sit directly on a buttery cream #F3E9C9 website surface and must blend naturally.
