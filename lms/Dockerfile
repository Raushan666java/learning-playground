FROM golang:1.27-bookworm AS backend
WORKDIR /src
COPY api/go.mod api/go.sum ./
RUN go mod download
COPY api/ ./
RUN CGO_ENABLED=0 go build -trimpath -o /studio .

FROM debian:bookworm-slim AS service
WORKDIR /srv/api
COPY --from=backend /studio ./studio
COPY web/ /srv/web/
RUN test -s /srv/web/data/catalog.json && mkdir -p storage && chown -R nobody storage
USER nobody
CMD ["sh","-c","./studio migrate --force && exec ./studio serve --host 0.0.0.0 --port 8000"]

FROM node:24-bookworm-slim AS frontend
WORKDIR /app
COPY next/package*.json ./
RUN npm ci
COPY next/ ./
ENV LMS_SERVICE_ORIGIN=http://service:8000
RUN npm run build
ENV NODE_ENV=production
USER node
CMD ["npm","start","--","--hostname","0.0.0.0"]
