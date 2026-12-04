ARG BASE_IMAGE=python:3.12-slim
FROM ${BASE_IMAGE}
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /opt/application
COPY agent.py sandbox.py server.py workload.py run.sh ./
USER root
RUN chmod 755 /opt/application/run.sh
CMD ["/opt/application/run.sh"]
