import "./globals.css";
import ClientShell from "../components/ClientShell";

export const metadata = {
  title: "ChainSentinel AI",
  description: "AI-powered Web3 security platform"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen">
        <ClientShell>{children}</ClientShell>
      </body>
    </html>
  );
}
