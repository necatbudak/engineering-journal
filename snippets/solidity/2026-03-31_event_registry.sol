// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract EventRegistry {
    event Recorded(address indexed author, bytes32 indexed digest, string note);

    function record(bytes32 digest, string calldata note) external {
        require(digest != bytes32(0), "empty digest");
        emit Recorded(msg.sender, digest, note);
    }
}
// Reviewed 2026-03-31
