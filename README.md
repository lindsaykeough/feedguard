# feedguard
FeedGuard is a Python project for studying how packet loss and network delays affect market data delivery between an exchange and a trading system.

## Current Features
- Generate simulated trades with a sequence number, timestamp, price, and quantity.
- Encode and decode each trade as a 24-byte binary message.
- List network interfaces and manage isolated Linux network environments using namespaces.
The market data and networking components currently run independently. In future updates, the plan is to connect them.

## Roadmap
1. Connect the exchange and trading system over virtual Ethernet and send trades using UDP multicast.
2. Detect missing, duplicate, and out-of-order messages. Replay missing trades.
3. Simulate packet loss, delays, and link failures. Measure latency, jitter, and recovery time across redundant routes.
4. Add a command-line interface and web dashboard to run experiments, chart results, and export benchmarks.

## Try FeedGuard
Choose a test below. Each setup downloads the required code into a separate folder.
<details>
<summary>Market data tests on Windows</summary>
Run in PowerShell with Git and Python installed.
git clone --branch feat/market-data-protocol https://github.com/lindsaykeough/feedguard.git feedguard-data
Set-Location feedguard-data
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
$env:PYTHONPATH = "$PWD\src"
.\.venv\Scripts\python.exe -m pytest tests/unit/test_protocol.py -v
</details><details>
<summary>Market data tests on Debian</summary>Install Git, Python, and virtual environment support, then run the protocol tests.
sudo apt install git python3 python3-venv
git clone --branch feat/market-data-protocol https://github.com/lindsaykeough/feedguard.git feedguard-data
cd feedguard-data
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
export PYTHONPATH="$PWD/src"
python -m pytest tests/unit/test_protocol.py -v
If src/feedguard/market_data.py is present, preview five trades.
python -c "from feedguard.market_data import generate_events; print(*generate_events(5), sep='\n')"
</details><details>
<summary>Network tests on Debian</summary>sudo apt update
sudo apt install git python3 python3-venv iproute2
git clone --branch feat/network-management https://github.com/lindsaykeough/feedguard.git feedguard-network
cd feedguard-network
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
export PYTHONPATH="$PWD/src"
List local interfaces and run the unit tests.
python -c "from feedguard.network.interfaces import list_interfaces; print(list_interfaces())"
python -m pytest tests/unit -q
The optional live test creates and removes two namespaces, fg-exchange and fg-trading. Existing namespaces are skipped.
ip netns list
sudo env PYTHONPATH="$PWD/src" .venv/bin/python -B -m pytest tests/integration/test_namespaces_live.py -v -p no:cacheprovider
ip netns list
The two lists should match. If cleanup stops early, remove only namespaces created by the test. For example, run sudo ip netns delete fg-exchange for a leftover exchange namespace.
</details>
