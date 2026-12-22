FROM node:14-alpine
WORKDIR /app
COPY package.json .
RUN npm install --no-audit --no-fund
COPY public public
COPY src src
# CI=true stops react-scripts exiting when stdin is closed (detached run)
ENV CI=true \
    CHOKIDAR_USEPOLLING=true \
    HOST=0.0.0.0
EXPOSE 3000
CMD ["npm", "start"]
