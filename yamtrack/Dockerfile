FROM ghcr.io/fuzzygrim/yamtrack:0.26.3@sha256:78497b454b2b52d3b1062f6fd238351d714cff0895db4369e49ace36f4622e75
USER root
LABEL org.opencontainers.image.title="Yamtrack for Home Assistant (unofficial)" \
      org.opencontainers.image.source="https://github.com/GEPEGE/home-assistant-apps" \
      org.opencontainers.image.licenses="AGPL-3.0-only" \
      org.opencontainers.image.description="Community packaging of FuzzyGrim's Yamtrack for Home Assistant OS"
# Upstream's relative chown does not traverse our /data/db symlink.
# Keep its startup logic, changing only the ownership target after migrations.
RUN apk add --no-cache redis \
    && test -x /entrypoint.sh \
    && test -f /etc/supervisord.conf \
    && mv /entrypoint.sh /upstream-entrypoint.sh \
    && grep -qx 'chown -R abc:abc db' /upstream-entrypoint.sh \
    && sed -i 's|^chown -R abc:abc db$|chown -R abc:abc /data/db|' /upstream-entrypoint.sh
COPY bootstrap.py patch_support_links.py /ha/
RUN python /ha/patch_support_links.py
COPY redis-supervisor.conf /ha/redis-supervisor.conf
COPY LICENSE NOTICE.md /ha/
RUN cat /ha/redis-supervisor.conf >> /etc/supervisord.conf
WORKDIR /yamtrack
CMD ["python", "/ha/bootstrap.py"]
