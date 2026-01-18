# Simple Access Control Demo

## Overview
This project demonstrates basic authentication, roles, and access control using a simple Python script.

## How It Works
- Authentication is simulated using hardcoded usernames.
- Each user is assigned a role (`admin` or `user`).
- Authorization is enforced by allowing access to specific actions based on role.

## CIA Triad Focus: Confidentiality
This app demonstrates **confidentiality** by ensuring users can only access actions permitted by their role. Unauthorized users are prevented from accessing restricted functionality.

## Example
- Admin users can access admin-only actions.
- Regular users can only access user-level actions.
