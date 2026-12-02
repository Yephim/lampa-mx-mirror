FROM nginx:1.30.8-alpine

# Pick up Alpine security patches newer than the published nginx tag.
RUN apk upgrade --no-cache

# Default template path for envsubst in official image
COPY nginx/templates/default.conf.template /etc/nginx/templates/default.conf.template

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1
