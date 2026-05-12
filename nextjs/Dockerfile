FROM node:20-alpine

RUN apk add --no-cache openssl openssl-dev libc6-compat

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

RUN rm -f .env

RUN npx prisma generate

EXPOSE 3000

CMD ["npm", "run", "dev"]