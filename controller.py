from pox.core import core
import pox.openflow.libopenflow_01 as of
import time

log = core.getLogger()

class FinalController:

    def __init__(self):
        core.openflow.addListeners(self)

        self.host_db = {}

        # CHANGE HERE
        self.MODE = "NORMAL"   # NORMAL / FAILURE

        log.info("CONTROLLER STARTED | MODE=%s", self.MODE)

    def _handle_PacketIn(self, event):

        packet = event.parsed
        in_port = event.port
        src_mac = str(packet.src)

        now = time.strftime("%H:%M:%S")

        # =========================
        # REAL IP EXTRACTION
        # =========================
        src_ip = None

        arp = packet.find('arp')
        ipv4 = packet.find('ipv4')

        if arp:
            src_ip = str(arp.protosrc)
        elif ipv4:
            src_ip = str(ipv4.srcip)

        # =========================
        # KEEP OLD IP (IMPORTANT)
        # =========================
        if src_mac in self.host_db:
            if src_ip is None:
                src_ip = self.host_db[src_mac]["ip"]

        # =========================
        # FALLBACK (ONLY FIRST TIME)
        # =========================
        if src_ip is None:
            src_ip = "LEARNING..."

        log.info("Packet from %s | IP=%s | Port=%s", src_mac, src_ip, in_port)

        # =========================
        # FAILURE MODE (BLOCK h1)
        # =========================
        if self.MODE == "FAILURE" and in_port == 1:

            log.info("BLOCKED HOST")

            self.host_db[src_mac] = {
                "ip": src_ip,
                "status": "BLOCKED",
                "time": now
            }

            self.print_db()
            return

        # =========================
        # NORMAL MODE
        # =========================
        self.host_db[src_mac] = {
            "ip": src_ip,
            "status": "ACTIVE",
            "time": now
        }

        # =========================
        # FORWARD (STABLE)
        # =========================
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)

        log.info("TRAFFIC ALLOWED")

        self.print_db()

    def print_db(self):

        print("\n====== HOST DATABASE ======")

        for mac, info in self.host_db.items():
            print(f"{mac} | {info['ip']} | {info['status']} | {info['time']}")

        print("===========================")


def launch():
    core.registerNew(FinalController)
