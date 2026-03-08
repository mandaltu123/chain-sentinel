// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/// @title ScamTokenDemo
/// @notice Demo token with intentionally risky behaviors for security testing.
contract ScamTokenDemo {
    string public name = "Scam Token Demo";
    string public symbol = "SCAM";
    uint8 public decimals = 18;
    uint256 public totalSupply;

    address public owner;
    bool public tradingPaused;

    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => bool) public blacklisted;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Blacklisted(address indexed account, bool status);
    event TradingPaused(bool status);

    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    modifier canTrade(address from, address to) {
        require(!tradingPaused, "Trading paused");
        require(!blacklisted[from] && !blacklisted[to], "Blacklisted");
        _;
    }

    constructor() {
        owner = msg.sender;
        _mint(msg.sender, 1_000_000 * (10 ** decimals));
    }

    // RISK: Owner can mint unlimited tokens at any time.
    function mint(address to, uint256 amount) external onlyOwner {
        _mint(to, amount);
    }

    // RISK: Owner can blacklist users, blocking transfers.
    function setBlacklist(address account, bool status) external onlyOwner {
        blacklisted[account] = status;
        emit Blacklisted(account, status);
    }

    // RISK: Owner can pause all trading.
    function setTradingPaused(bool status) external onlyOwner {
        tradingPaused = status;
        emit TradingPaused(status);
    }

    // RISK: Suspicious restriction that blocks transfers to the owner.
    function transfer(address to, uint256 amount) external canTrade(msg.sender, to) returns (bool) {
        require(to != owner, "Transfers to owner blocked");
        _transfer(msg.sender, to, amount);
        return true;
    }

    function approve(address spender, uint256 amount) external returns (bool) {
        allowance[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

    function transferFrom(address from, address to, uint256 amount) external canTrade(from, to) returns (bool) {
        uint256 allowed = allowance[from][msg.sender];
        require(allowed >= amount, "Allowance too low");
        allowance[from][msg.sender] = allowed - amount;
        _transfer(from, to, amount);
        return true;
    }

    // RISK: Owner can drain liquidity by moving all tokens from a pool address.
    function drainLiquidity(address pool) external onlyOwner {
        uint256 amount = balanceOf[pool];
        _transfer(pool, owner, amount);
    }

    function _mint(address to, uint256 amount) internal {
        totalSupply += amount;
        balanceOf[to] += amount;
        emit Transfer(address(0), to, amount);
    }

    function _transfer(address from, address to, uint256 amount) internal {
        require(balanceOf[from] >= amount, "Balance too low");
        balanceOf[from] -= amount;
        balanceOf[to] += amount;
        emit Transfer(from, to, amount);
    }
}
