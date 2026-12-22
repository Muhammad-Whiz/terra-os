import type { Metadata, Viewport } from "next";
import { DM_Sans, DM_Serif_Display, IBM_Plex_Mono } from "next/font/google";
import "./globals.css";
import { Toaster } from "@/components/ui/toaster";
import { ThemeProvider } from "@/components/theme-provider";

const dmSans = DM_Sans({
  variable: "--font-dm-sans",
  subsets: ["latin"],
  display: "swap",
});

const dmSerif = DM_Serif_Display({
  variable: "--font-dm-serif",
  subsets: ["latin"],
  weight: "400",
  display: "swap",
});

const plexMono = IBM_Plex_Mono({
  variable: "--font-plex-mono",
  subsets: ["latin"],
  weight: ["400", "500"],
  display: "swap",
});

export const metadata: Metadata = {
  title: {
    default: "Terra OS: Platform Belajar Geospasial Indonesia",
    template: "%s | Terra OS",
  },
  description:
    "Dari silabus universitas menuju kompetensi geospasial nyata. Sistem pembelajaran geografi, GIS, penginderaan jauh, dan sains kebumian untuk mahasiswa di seluruh Indonesia.",
  keywords: ["geografi", "GIS", "penginderaan jauh", "geomatika", "belajar geospasial", "Indonesia", "QGIS"],
  openGraph: {
    title: "Terra OS",
    description: "Platform Belajar Geospasial Indonesia",
    siteName: "Terra OS",
    type: "website",
  },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#F7F7F2" },
    { media: "(prefers-color-scheme: dark)", color: "#0F1D19" },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="id" suppressHydrationWarning>
      <body className={`${dmSans.variable} ${dmSerif.variable} ${plexMono.variable} font-sans antialiased min-h-screen flex flex-col`}>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem disableTransitionOnChange>
          {children}
          <Toaster />
        </ThemeProvider>
      </body>
    </html>
  );
}
