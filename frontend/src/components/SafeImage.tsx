"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";

interface SafeImageProps {
  src: string;
  alt: string;
  sizes: string;
  priority?: boolean;
  className?: string;
  fallback?: React.ReactNode;
}

/**
 * Reusable Next.js Image wrapper with graceful error fallback.
 * Guarantees missing or failed image requests never render broken placeholders.
 */
export default function SafeImage({
  src,
  alt,
  sizes,
  priority = false,
  className = "object-cover",
  fallback,
}: SafeImageProps) {
  const [hasError, setHasError] = useState(false);

  useEffect(() => {
    setHasError(false);
  }, [src]);

  if (hasError || !src) {
    if (fallback) {
      return <>{fallback}</>;
    }
    return (
      <div
        aria-hidden="true"
        className="absolute inset-0 bg-gradient-to-br from-cockpit-elevated via-cockpit-bay to-cockpit"
      />
    );
  }

  return (
    <Image
      src={src}
      alt={alt}
      fill
      sizes={sizes}
      priority={priority}
      className={className}
      onError={() => setHasError(true)}
    />
  );
}
