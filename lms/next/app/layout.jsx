export const metadata = {
  title: "Journey Learning Studio",
  manifest: "/lms/manifest.webmanifest",
};
export default function Layout({ children }) {
  return (
    <html lang="en">
      <head>
        <link rel="stylesheet" href="/lms/studio.css" />
      </head>
      <body>{children}</body>
    </html>
  );
}
