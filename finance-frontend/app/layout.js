import "./globals.css";

export const metadata = {
  title: "Finance Frontend",
  description: "Simple frontend for Finance API",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
