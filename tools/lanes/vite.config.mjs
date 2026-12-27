// Serves the film set. The site's models live under /3d/ once built, so point that back at the source files.
export default { root: process.cwd(), publicDir: false, server: { port: 5199, strictPort: true, host: '127.0.0.1', proxy: { '/3d/': { target: 'http://127.0.0.1:5199', rewrite: (p) => p.replace('/3d/', '/') } } } };
