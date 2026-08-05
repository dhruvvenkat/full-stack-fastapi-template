# Resource-Level Access Controls

## Overview

Currently, items can only be accessed by their owner or by a system administrator. We want to allow item owners to share their items with other registered users for collaborative viewing and editing.

The system should support permissions that apply to individual items rather than globally across the application.

## Goals

An item owner or administrator should be able to assign one of two access levels to another user:

* **Viewer:** may view the item.
* **Editor:** may view and edit the item.

Users who have not been granted access should remain restricted from the item.

Permissions should be specific to each item. A user may therefore be an editor for one item, a viewer for another, and restricted from others.

## Requirements

### Item access

The application must keep track of which users have viewer or editor access to each item.

New items should initially be accessible only to their owner and administrators.

The owner or an administrator must be able to:

* grant access to another user;
* change a user’s access level;
* revoke a user’s access;
* inspect who currently has access.

### Authorization

Item endpoints should enforce the user’s access level.

* Viewers may view an item.
* Editors may view and edit an item.
* Only owners and administrators may delete an item or manage its permissions.
* Users without sufficient access should receive a `403 Forbidden` response.

Authorization logic should be reusable where practical rather than duplicated unnecessarily across endpoints.

### Item listings

Items shared with a user should appear when that user retrieves their available items.

The listing should preserve the existing behaviour for item owners and administrators.

## Acceptance Criteria

* An owner can grant viewer access to another registered user.
* A viewer can view the shared item but cannot edit or delete it.
* An owner can grant editor access to another registered user.
* An editor can view and edit the shared item but cannot delete it.
* An owner can change or revoke another user’s access.
* A user without access cannot view or modify the item.
* Shared items appear in the authorized user’s item listing.
* Existing owner and administrator access continues to work.
* The change includes appropriate automated tests.

