const origin = process.env.LMS_API_ORIGIN ?? 'http://127.0.0.1:4173';
export default {
  basePath: process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '',
  async rewrites() {
    return [{ source: '/api/:path*', destination: origin + '/api/:path*' }];
  },
};
