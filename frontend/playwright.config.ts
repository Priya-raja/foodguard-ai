import { defineConfig } from "@playwright/test";
const publicURL = process.env.FOODGUARD_PUBLIC_URL;

export default defineConfig({
  testDir: "./tests/browser",
  fullyParallel: false,
  use: { baseURL: publicURL ?? "http://127.0.0.1:4173", headless: true },
  webServer: publicURL ? undefined : {
    command: "python3 -m http.server 4173 --bind 127.0.0.1 --directory out",
    url: "http://127.0.0.1:4173",
    reuseExistingServer: true,
  },
  projects: [
    { name: "desktop", use: { viewport: { width: 1440, height: 1000 } } },
    { name: "tablet", use: { viewport: { width: 768, height: 1024 } } },
    {
      name: "mobile",
      use: {
        viewport: { width: 390, height: 844 },
        isMobile: true,
        hasTouch: true,
      },
    },
  ],
});
