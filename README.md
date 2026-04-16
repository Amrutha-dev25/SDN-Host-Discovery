---

# SDN Host Discovery Service using Mininet and POX Controller

**Name:** Amrutha Kattimani
**SRN:** PES1UG24CS054

---

## 1. Problem Statement

This project implements a Software Defined Networking (SDN) based Host Discovery Service using Mininet and a POX controller.

The aim is to demonstrate:

* Interaction between controller and switches
* Flow rule design using match–action logic
* Observation of network behavior under different conditions

The controller dynamically identifies hosts, maintains a host database, and enforces forwarding or blocking policies based on the defined mode.

---

## 2. Objectives

* Dynamically detect hosts in the network
* Maintain a host database containing MAC, IP, and port information
* Implement OpenFlow match–action rules
* Demonstrate normal and failure scenarios
* Analyze network performance using:

  * Ping for latency
  * Iperf for throughput

---

## 3. System Setup

### Requirements

* Ubuntu virtual machine
* Mininet
* POX controller
* Python 3

---

### Installation

If Mininet is not installed:

sudo apt update
sudo apt install mininet -y
sudo apt install openvswitch-switch -y

---

## 4. Network Topology

The network topology consists of:

* 1 switch (s1)
* 3 hosts (h1, h2, h3)

All hosts are connected to a single OpenFlow switch.

---

## 5. Execution Steps

### Step 1: Start the Controller


cd ~/pox
./pox.py openflow.of_01 controller


---

### Step 2: Start Mininet


sudo mn -c
sudo mn --custom topology.py --topo mytopo --controller=remote


---

## 6. Test Scenarios

### Scenario 1: Normal Mode

#### Connectivity Test


pingall


Expected result:

* 0% packet loss
* All hosts can communicate successfully

---

#### Throughput Test

On h2:
iperf -s


On h1:
iperf -c 10.0.0.2


Expected result:

* Successful connection
* Bandwidth is displayed in Mbps

---

### Scenario 2: Failure Mode (Controller Blocking)

Set controller mode:
self.MODE = "FAILURE"

Restart the setup and test:
h1 ping h2

Expected result:

* Destination host unreachable
* 100% packet loss

Throughput test:
h1 iperf -c 10.0.0.2

Expected result:
* Connection fails or no bandwidth reported

---

### Scenario 3: Link Failure

Bring link down:
link h1 s1 down

Test connectivity:
h1 ping h2

Expected result:
* Packet loss or unreachable host


Restore link:
link h1 s1 up

Test again:
h1 ping h2

Expected result:
* Connectivity restored

---

## 7. Flow Rule Verification

To verify installed flow rules:
ovs-ofctl dump-flows s1

Expected output:
* Flow entries showing match conditions and corresponding actions

---

## 8. Performance Analysis

| Metric           | Tool  | Observation                   |
| ---------------- | ----- | ----------------------------- |
| Latency          | ping  | Low latency in normal mode    |
| Throughput       | iperf | High bandwidth in normal mode |
| Failure behavior | ping  | Packet loss in failure mode   |
| Flow rules       | ovs   | Correct match–action entries  |

---

## 9. Outputs and Screenshots

The following outputs should be included in the report:

* Ping results (normal and failure mode)
* Iperf results (successful and failed runs)
* Link down and recovery demonstration
* Flow table entries
* Controller logs
* Host database updates

---

## 10. Controller Logic Explanation

* The controller listens for Packet-In events from switches
* Extracts host information such as MAC address, IP address, and switch port
* Maintains a dynamic host database
* Applies rules based on mode:

  * Normal mode: forwards traffic normally
  * Failure mode: blocks traffic
* Installs flow rules using OpenFlow protocol

---

## 11. Validation

The system was tested under the following conditions:

* Normal communication using ping and iperf
* Traffic blocking in failure mode
* Link failure and recovery scenarios

This confirms:

* Correct host discovery
* Proper flow rule enforcement
* Expected network behavior under different conditions

---

## 12. References

1. [https://mininet.org/overview/](https://mininet.org/overview/)
2. [https://mininet.org/walkthrough/](https://mininet.org/walkthrough/)
3. [https://github.com/mininet/mininet](https://github.com/mininet/mininet)
4. POX Controller documentation

---

## 13. Conclusion

This project demonstrates a basic SDN-based host discovery system using Mininet and a POX controller.

It successfully shows:

* Controller-driven decision making
* Match–action based flow control
* Network monitoring and control capabilities
* Behavior differences under normal and failure conditions

The implementation highlights how SDN allows flexible and programmable network management.

---



