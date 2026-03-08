## Demo Script (Under 1 Minute)

1) **Deploy the malicious contract**  
   Deploy `ScamTokenDemo` to BNB testnet using Remix or Hardhat.

2) **ChainSentinel detects deployment**  
   The block listener sees the new contract in the next block.

3) **Risk analysis runs**  
   The bytecode analyzer flags unlimited minting, blacklist, pause, and liquidity drain patterns.

4) **Alert appears on dashboard**  
   Open `http://localhost:8010/` and refresh to see the new alert.

5) **Judges see the warning**  
   Point to the risk score and issues list to show how the system protects users.
