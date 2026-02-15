import express from 'express';
import cors from 'cors';
import axios from 'axios';
import { searchEmma } from './services/emmaService';
import { searchFidelity } from './services/fidelityService';
import { searchBloomberg } from './services/bloombergService';
import { resolveCusipPrefix } from './intelligence/cusipResolver';
import { correlateStateFileNumber } from './intelligence/stateFileCorrelator';
import { classifyBondType } from './intelligence/bondTypeClassifier';
import { analyzeEraPatterns } from './intelligence/eraAnalyzer';
import { Bond } from './types';
import corpusRouter from './routes/corpus';
import agentRouter from './routes/agent';
import { f14Middleware } from "./middleware/f14Middleware";

async function main() {
    const app = express();
    const port = 3002;

    app.use(cors());
    app.use(express.json());
    app.use('/api', corpusRouter);
    app.use('/api', agentRouter);

    app.get('/', (req, res) => {
        res.send('Bond Intelligence Cockpit Backend is running!');
    });

    // --- API Endpoints ---

    // POST /api/search - Search for bonds from all sources
    app.post('/api/search', async (req, res) => {
        const { query } = req.body;
        if (!query) {
            return res.status(400).json({ error: 'Search query is required.' });
        }

        try {
            const [emmaResults, fidelityResults, bloombergResults] = await Promise.all([
                searchEmma(query),
                searchFidelity(query),
                searchBloomberg(query)
            ]);

            let allResults: Bond[] = [...emmaResults, ...fidelityResults, ...bloombergResults];

            // Add CUSIP prefix and classify bond type
            allResults = allResults.map(bond => ({
                ...bond,
                cusipPrefix: resolveCusipPrefix(bond.issuer),
                bondCategory: classifyBondType(bond.details)
            }));

            res.json(allResults);
        } catch (error) {
            console.error(error);
            res.status(500).json({ error: 'An error occurred while searching bonds.' });
        }
    });

    // POST /api/analyze/era - Analyze issuance patterns for a given year
    app.post('/api/analyze/era', async (req, res) => {
        const { year } = req.body;
        if (!year || typeof year !== 'number') {
            return res.status(400).json({ error: 'A valid year is required.' });
        }

        try {
            const allBonds: Bond[] = [
                ...(await searchEmma(year.toString())),
                ...(await searchFidelity(year.toString())),
                ...(await searchBloomberg(year.toString()))
            ];

            const analysis = analyzeEraPatterns(allBonds, year);
            res.json(analysis);
        } catch (error) {
            console.error(error);
            res.status(500).json({ error: 'An error occurred while analyzing the era.' });
        }
    });

    // --- F13 Caller ---
    const callF13 = async (prompt: string) => {
        try {
            const response = await axios.post('http://localhost:5000/agent/chat', { user_input: prompt });
            return response.data;
        } catch (error) {
            console.error('Error calling F13 service:', error);
            return { error: 'F13 service unavailable' };
        }
    };

    // --- AI Pipeline: F14 → F13 ---
    app.post("/ai/generate", f14Middleware, async (req, res) => {
        try {
            const reframedPrompt = req.body.prompt;
            const f13Response = await callF13(reframedPrompt);

            return res.json({
                f14: (req as any).f14,
                f13: f13Response,
            });
        } catch (err: any) {
            return res.status(500).json({ error: err.message });
        }
    });

    // --- Start Server ---
    await new Promise<void>((resolve) => {
        app.listen(port, () => {
            console.log(`Backend server listening at http://localhost:${port}`);
            resolve();
        });
    });
}

main();

