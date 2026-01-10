// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Counter {
    uint256 public count;

    event Incremented(address indexed caller, uint256 newValue);

    function increment() external {
        count += 6;
        emit Incremented(msg.sender, count);
    }
}
// Reviewed 2026-01-10
