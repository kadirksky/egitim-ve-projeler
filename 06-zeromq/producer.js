const zmq = require("zeromq");

const socket = new zmq.Push();

function bekle(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function runProducer() {
  await socket.bind("tcp://127.0.0.1:9000");
  console.log("Producer veri gönderme işlemi için hazır. Göndermek için Enter'a bas:");

  process.stdin.once("data", async () => {
    for (let i = 0; i < 10; i++) {
      await socket.send(`Bu bilgi producer tarafından gönderilmiştir: ${i}`);
      await bekle(200);
    }
  });
}

runProducer();