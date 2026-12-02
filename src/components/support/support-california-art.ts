import { cup as inkCup } from "./support-art";

export const porch = {
  src: "/images/support/porch-california-v2.webp",
  width: 1536,
  height: 1024,
} as const;

export const mailbox = {
  src: "/images/support/mailbox-california-v2.webp",
  width: 984,
  height: 1598,
} as const;

export const parcel = {
  src: "/images/support/parcel-california-v2.webp",
  width: 1100,
  height: 1009,
} as const;

export const book = {
  src: "/images/support/book-california-v2.webp",
  width: 1100,
  height: 733,
} as const;

export const cup = {
  ...inkCup,
  src: "/images/support/cup-california-v1.webp",
} as const;
