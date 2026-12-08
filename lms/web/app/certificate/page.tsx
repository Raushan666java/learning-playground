'use client';

import { useEffect, useState } from 'react';

export default function CertificatePage() {
  const [certificate, setCertificate] = useState<{ id: string; course: string; issued_at: string } | null>();
  useEffect(() => {
    const id = new URLSearchParams(window.location.search).get('id');
    if (!id) { setCertificate(null); return; }
    fetch((process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/api/certificate?id=' + encodeURIComponent(id), { cache: 'no-store' })
      .then((response) => response.ok ? response.json() : null).then(setCertificate).catch(() => setCertificate(null));
  }, []);
  return <main>
    <a href={(process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/'}>Learning Playground</a>
    <h1>Completion certificate</h1>
    {certificate === undefined && <p>Verifying certificate…</p>}
    {certificate === null && <p>Certificate not found.</p>}
    {certificate && <article>
      <h2>{certificate.course}</h2>
      <p>Issued {new Date(certificate.issued_at).toLocaleDateString()}</p>
      <p>Certificate ID <code>{certificate.id}</code></p>
    </article>}
  </main>;
}
