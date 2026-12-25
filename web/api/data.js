import { createClient } from "@libsql/client";

const db = createClient({
    url: process.env.TURSO_DATABASE_URL,
    authToken: process.env.TURSO_AUTH_TOKEN,
});

export default async function handler(req, res) {
    res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate");
    const result = await db.execute(
        "SELECT title, datePublished, link, summary, RSS FROM articles ORDER BY rowid DESC LIMIT 250"
    );
    const time = (row) => Date.parse(row.datePublished) || 0;
    const rows = [...result.rows].sort((a, b) => time(b) - time(a));
    res.status(200).json(rows);
}