
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract VotingSystem {

    address public owner;

    struct Candidate {
        uint256 id;
        string name;
        uint256 voteCount;
    }

    Candidate[] public candidates;

    mapping(address => bool) public hasVoted;

    bool public votingEnded;

    event CandidateAdded(uint256 indexed id, string name);
    event VoteCast(uint256 indexed candidateId, address indexed voter);
    event VotingEnded();

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner allowed");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function addCandidate(string memory name) public onlyOwner {
        require(!votingEnded, "Voting has ended");
        require(bytes(name).length > 0, "Name required");

        uint256 id = candidates.length;

        candidates.push(Candidate({
            id: id,
            name: name,
            voteCount: 0
        }));

        emit CandidateAdded(id, name);
    }

    function vote(uint256 candidateId) public {
        require(!votingEnded, "Voting has ended");
        require(!hasVoted[msg.sender], "Already voted");
        require(candidateId < candidates.length, "Invalid candidate");

        hasVoted[msg.sender] = true;
        candidates[candidateId].voteCount++;

        emit VoteCast(candidateId, msg.sender);
    }

    function endVoting() public onlyOwner {
        require(!votingEnded, "Already ended");

        votingEnded = true;
        emit VotingEnded();
    }

    function getCandidates()
        public
        view
        returns (Candidate[] memory)
    {
        return candidates;
    }

    function getWinner()
        public
        view
        returns (string memory winnerName, uint256 winnerVotes)
    {
        require(votingEnded, "Voting is still active");
        require(candidates.length > 0, "No candidates");

        uint256 maxVotes = 0;
        uint256 winnerIndex = 0;

        for (uint256 i = 0; i < candidates.length; i++) {
            if (candidates[i].voteCount > maxVotes) {
                maxVotes = candidates[i].voteCount;
                winnerIndex = i;
            }
        }

        return (candidates[winnerIndex].name, maxVotes);
    }
}
