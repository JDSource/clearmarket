// Retired regime pointer (see ciro-26-0076.astro). Machine clients that still
// request the old file get a small object naming its replacement.
import type { APIRoute } from 'astro';

export const GET: APIRoute = () =>
  new Response(
    JSON.stringify(
      {
        regime: 'ciro-26-0076',
        status: 'retired',
        retired_on: '2026-12-29',
        reason:
          'CIRO Administrative Bulletin 26-0215 (Oct 16, 2026) replaced the terms of Bulletin 26-0076.',
        superseded_by: 'ciro-26-0215',
        current: 'https://clearmarket.fyi/screens/ciro-26-0215.json',
      },
      null,
      2
    ),
    { headers: { 'Content-Type': 'application/json; charset=utf-8' } }
  );
