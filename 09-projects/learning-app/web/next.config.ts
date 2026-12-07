import type { NextConfig } from 'next';

const backend = (process.env.LEARNING_API_ORIGIN || 'http://127.0.0.1:8000').replace(/\/+$/, '');

const config: NextConfig = {
  transpilePackages: ['@learning/study'],
  async rewrites() {
    return [
      { source: '/api/study/:path*', destination: `${backend}/api/study/:path*` },
      { source: '/api/preparations/:path*', destination: `${backend}/api/preparations/:path*` },
    ];
  },
};

export default config;
