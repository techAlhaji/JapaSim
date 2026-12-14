/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  images: {
    // Serve our pre-optimized 19–57 KB WebP assets directly from Vercel's CDN
    // without routing through /_next/image, which can fail in Vercel multi-service mode.
    unoptimized: true,
  },
  async rewrites() {
    // On Vercel (and `vercel dev`), top-level vercel.json routes /api/* to the FastAPI service.
    // During standalone local `next dev`, proxy /api/* to the local Uvicorn server.
    if (process.env.NODE_ENV === "development" && !process.env.VERCEL) {
      return [
        {
          source: "/api/:path*",
          destination: "http://127.0.0.1:8000/api/:path*",
        },
      ];
    }
    return [];
  },
};

export default nextConfig;
