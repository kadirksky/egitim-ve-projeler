const zmq = require("zeromq");

const socket = new zmq.Publisher();

async function runPublisher() {
  await socket.bind("tcp://127.0.0.1:9001");
  console.log("Publisher hazır. Format -> kanal:mesaj (Çıkmak için q)");

  process.stdin.on("data", async (data) => {
    const userMessage = data.toString().replace(/\r?\n$/, "");

    if (userMessage === "q") {
      console.log("Uygulama sonlandırıldı.");
      process.exit(0);
    }

    if (userMessage.includes(":")) {
      const parts = userMessage.split(":");
      if (parts.length === 2) {
        const [channel, message] = parts;
        await socket.send([channel, message]);
      } else {
        console.log("Yanlış format! Kullanım -> kanal:mesaj");
      }
    } else {
      console.log("Yanlış format! Kullanım -> kanal:mesaj");
    }
  });
}

runPublisher();