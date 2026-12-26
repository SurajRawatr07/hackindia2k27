
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract EthereumWallet {
    address public owner;

    event Deposit(address indexed sender, uint256 amount);
    event Withdrawal(address indexed receiver, uint256 amount);

    constructor() {
        owner = msg.sender;
    }

    receive() external payable {
        emit Deposit(msg.sender, msg.value);
    }

    function deposit() external payable {
        require(msg.value > 0, "Deposit must be greater than zero");
        emit Deposit(msg.sender, msg.value);
    }

    function withdraw(uint256 amount) external {
        require(msg.sender == owner, "Only owner can withdraw");
        require(amount <= address(this).balance, "Insufficient balance");

        payable(owner).transfer(amount);
        emit Withdrawal(owner, amount);
    }

    function getBalance() external view returns (uint256) {
        return address(this).balance;
    }
}
