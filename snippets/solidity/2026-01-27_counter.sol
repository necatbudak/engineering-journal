// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Counter {
    uint256 public count;

    event Incremented(address indexed caller, uint256 newValue);

    function increment() external {
        count += 5;
        emit Incremented(msg.sender, count);
    }
}
// Reviewed 2026-01-27
