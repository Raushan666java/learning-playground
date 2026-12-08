FROM node:24-bookworm-slim AS api
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY api ./api
COPY lessons ./lessons
USER node
CMD ["node", "api/server.mjs"]

FROM node:24-bookworm-slim AS web
WORKDIR /app
COPY web/package.json web/package-lock.json ./
RUN npm ci
COPY web ./
ARG LMS_API_ORIGIN=http://api:4173
ENV LMS_API_ORIGIN=${LMS_API_ORIGIN}
ENV NEXT_PUBLIC_LMS_BASE_PATH=/lms
RUN npm run build
ENV NODE_ENV=production
USER node
CMD ["npm", "run", "start", "--", "--hostname", "0.0.0.0"]
