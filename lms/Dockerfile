FROM php:8.3-apache AS service
RUN docker-php-ext-install pdo_mysql
COPY web/ /var/www/html/
RUN test -s /var/www/html/data/catalog.json

FROM node:24-bookworm-slim AS frontend
WORKDIR /app
COPY next/package*.json ./
RUN npm ci
COPY next/ ./
ENV LMS_SERVICE_ORIGIN=http://service
RUN npm run build
ENV NODE_ENV=production
USER node
CMD ["npm","start","--","--hostname","0.0.0.0"]
