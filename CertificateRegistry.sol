
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CertificateRegistry {

    address public owner;

    struct Certificate {
        string studentName;
        string courseName;
        uint256 issueDate;
        bool revoked;
    }

    mapping(bytes32 => Certificate) public certificates;

    event CertificateIssued(bytes32 indexed id, string studentName);
    event CertificateRevoked(bytes32 indexed id);

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner allowed");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    // Issue a new certificate
    function issueCertificate(
        bytes32 id,
        string memory studentName,
        string memory courseName
    ) public onlyOwner {

        require(certificates[id].issueDate == 0, "Certificate already exists");
        require(bytes(studentName).length > 0, "Student name required");

        certificates[id] = Certificate({
            studentName: studentName,
            courseName: courseName,
            issueDate: block.timestamp,
            revoked: false
        });

        emit CertificateIssued(id, studentName);
    }

    // Revoke a certificate
    function revokeCertificate(bytes32 id) public onlyOwner {
        require(certificates[id].issueDate != 0, "Certificate not found");

        certificates[id].revoked = true;

        emit CertificateRevoked(id);
    }

    // Verify certificate
    function verifyCertificate(bytes32 id)
        public
        view
        returns (bool, string memory, string memory, bool)
    {
        Certificate memory cert = certificates[id];

        require(cert.issueDate != 0, "Certificate not found");

        return (
            !cert.revoked,
            cert.studentName,
            cert.courseName,
            cert.revoked
        );
    }
}
