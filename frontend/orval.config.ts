import { defineConfig } from 'orval';

export default defineConfig({
  api: {
    input: {
      target: 'http://195.133.40.204:8000/openapi.json',
    },
    output: {
      mode: 'single',
      target: './src/api/generated.ts',
      client: 'fetch',
      baseUrl: 'http://127.0.0.1:8000',
    },
  },
});
