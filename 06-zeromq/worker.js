const zmq = require("zeromq");

const socket = new zmq.Pull();

async function runWorker() {
  await socket.connect("tcp://127.0.0.1:9000");
  console.log("Producer'a bağlanıldı.");

  for await (const [msg] of socket) {
    console.log(`Gelen mesaj: ${msg.toString()}`);
  }
}

runWorker();