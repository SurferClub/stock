ARG VERSION=3.12-slim
FROM python:${VERSION} as base
COPY --from=ghcr.io/astral-sh/uv /uv /uvx /bin/
RUN apt-get update && apt-get install -y --no-install-recommends

RUN mkdir /app
WORKDIR /app
COPY . .

RUN --mount=type=cache,target=/root/.cache/uv \ 
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml\
    --mount=type=bind,src=uv.lock,dst=uv.lock\
    uv sync --frozen 


RUN mkdir data && \
    uv run manage.py makemigrations && \
    uv run manage.py migrate

EXPOSE 9000

CMD [ "uv", "run", "manage.py", "runserver", "0.0.0.0:9000"]

FROM base as packed
ARG app=inventario

RUN uv init --bare packages/django-${app} --build-backend setuptools 
COPY --from=base app/${app} packages/django-${app}/django-${app}
RUN uv build --directory /app/packages/django-${app} --wheel

FROM base as production

RUN uv run manage.py makemigrations && \
    uv run manage.py migrate

ENTRYPOINT ["uv", "run", "gunicorn" ,"stock.wsgi" ,"--bind"  ]
CMD [ "0.0.0.0:9000" ]