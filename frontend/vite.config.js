import { defineConfig, loadEnv } from 'vite';
import vue from '@vitejs/plugin-vue';

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), '');
  const devHost = env.VITE_DEV_SERVER_HOST ?? '0.0.0.0';
  const allowedHosts = (env.VITE_ALLOWED_HOSTS ?? '')
    .split(',')
    .map((host) => host.trim())
    .filter(Boolean);

  return {
    plugins: [vue()],
    server: {
      host: devHost,
      port: Number(env.VITE_DEV_SERVER_PORT ?? 5173),
      open: false,
      allowedHosts: allowedHosts.length ? allowedHosts : true,
    },
    preview: {
      port: 4173,
    },
    define: {
      __API_BASE_URL__: JSON.stringify(
        env.VITE_API_BASE_URL ?? env.VUE_APP_API_URL ?? 'http://localhost:5000/api'
      ),
    },
  };
});
