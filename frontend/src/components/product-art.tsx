import Image from "next/image";
import { products } from "@/lib/demo";
export function ProductArt({ index, priority = false, editorial = false }: { index: number; priority?: boolean; editorial?: boolean }) {
  const source = editorial && index === 1 ? "/images/spread-editorial.webp" : `/images/food-${String(index + 1).padStart(3, "0")}-v2.webp`;
  return <Image src={source} alt={`Illustrative photograph of ${products[index].product_name}; fictional demonstration product`} fill sizes="(max-width: 600px) 90vw, (max-width: 1000px) 50vw, 560px" priority={priority} loading={priority ? undefined : "eager"} className="food-photograph" />;
}
