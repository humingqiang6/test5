// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title Simple ERC-20 Token
 * @dev This is a simple implementation of the ERC-20 standard for demonstration purposes.
 */
contract SimpleERC20Token {
    // Token metadata
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;

    // Balances and allowances
    mapping(address => uint256) private _balances;
    mapping(address => mapping(address => uint256)) private _allowances;

    // Events for transfers and approvals
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    /**
     * @dev Constructor to initialize the token with name, symbol, decimals, and initial supply.
     * @param _name Name of the token
     * @param _symbol Symbol of the token
     * @param _decimals Number of decimals for the token
     * @param _initialSupply Initial supply of tokens to be assigned to the contract creator
     */
    constructor(
        string memory _name,
        string memory _symbol,
        uint8 _decimals,
        uint256 _initialSupply
    ) {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _initialSupply * 10**_decimals;
        _balances[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply);
    }

    /**
     * @dev Returns the balance of an account.
     * @param account Address of the account
     * @return Balance of the account
     */
    function balanceOf(address account) public view returns (uint256) {
        return _balances[account];
    }

    /**
     * @dev Transfers tokens from the caller's account to another account.
     * @param to Address of the recipient
     * @param value Amount of tokens to transfer
     * @return True if the transfer was successful
     */
    function transfer(address to, uint256 value) public returns (bool) {
        _transfer(msg.sender, to, value);
        return true;
    }

    /**
     * @dev Returns the remaining number of tokens that the spender is allowed to spend on behalf of the owner.
     * @param owner Address of the token owner
     * @param spender Address of the spender
     * @return Remaining allowance
     */
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowances[owner][spender];
    }

    /**
     * @dev Approves the spender to spend a specified number of tokens on behalf of the caller.
     * @param spender Address of the spender
     * @param value Amount of tokens to approve
     * @return True if the approval was successful
     */
    function approve(address spender, uint256 value) public returns (bool) {
        _approve(msg.sender, spender, value);
        return true;
    }

    /**
     * @dev Transfers tokens from one account to another using the allowance mechanism.
     * @param from Address of the sender
     * @param to Address of the recipient
     * @param value Amount of tokens to transfer
     * @return True if the transfer was successful
     */
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        _transfer(from, to, value);
        uint256 currentAllowance = _allowances[from][msg.sender];
        require(currentAllowance >= value, "ERC20: transfer amount exceeds allowance");
        _approve(from, msg.sender, currentAllowance - value);
        return true;
    }

    /**
     * @dev Internal function to handle token transfers.
     * @param from Address of the sender
     * @param to Address of the recipient
     * @param value Amount of tokens to transfer
     */
    function _transfer(address from, address to, uint256 value) internal {
        require(from != address(0), "ERC20: transfer from the zero address");
        require(to != address(0), "ERC20: transfer to the zero address");

        uint256 fromBalance = _balances[from];
        require(fromBalance >= value, "ERC20: transfer amount exceeds balance");
        _balances[from] = fromBalance - value;
        _balances[to] += value;

        emit Transfer(from, to, value);
    }

    /**
     * @dev Internal function to set the allowance for a spender.
     * @param owner Address of the token owner
     * @param spender Address of the spender
     * @param value Amount of tokens to approve
     */
    function _approve(address owner, address spender, uint256 value) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
}