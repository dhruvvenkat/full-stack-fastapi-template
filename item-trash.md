# Item Trash and Restoration

## Overview
Currently there is no 'Trash' buffer that sits between a user deleting an item and that item actually being removed from the database. This is a problem because if a user mistakenly deletes the wrong file, they could lose the file permanently.

We want to implement a trashing feature so that, when invoking the existing delete operation on an item, that item's state is changed to 'Trashed' instead of being deleted from the entire database. This way, if the user mistakenly deleted an item they can retrieve it later (see below for restoration behavior details).

## Goals

Deleting an item should move it to a trashed state instead of immediately deleting it from the database.

Trashed items should not appear in normal item listings.

Trashed items should not be viewable or accessible in normal operations.

Trashed items should be restorable.

Trashed items should be permanently deletable.

## Requirements

### Auth and permissions
 - Only an item's owner or a system administrator may trash an item
 - Users may only view trashed items that they own, while system administrators can view all trashed items globally
 - Only the item's owner or a system administrator may restore an item from the trash
 - Only an item's owner or a system administrator may permanently delete an item
 - Users without sufficient permission to trash, restore, or delete a file should receive a `403 forbidden` response

### Trash listing
 - Users should be able to retrieve a list of their trashed items
 - System administrators should retain access to trashed items according to the application's existing administrator behavior
 - Active and trashed items should not appear together in the normal item listing; only active items

### Restoration behavior
 - Restoring an item should make it available through the normal item endpoints again
 - Restoring an item should preserve its existing data and ownership
 - The system should define what happens when a user attempts to restore an item that is not currently trashed

### Permanent deletion
 - Permanently deleting an item should remove it from the database
 - An item should need to be trashed before it can be permanently deleted
 - Any records or relationships that depend on the item should be handled safely when it is permanently deleted
 - The system should define what happens when permanent deletion is requested for an active or nonexistent item

## Acceptance Criteria
 - If a trashed item is permanently deleted, it should be entirely removed from the database; subsequent attempts to retrieve it should return the same response as attempting to retrieve a nonexistent file
 - Only item owners and sysadmins should be allowed to trash/permanently delete items; unauthorized users should receieve a `403 forbidden` error
 - A list of all of a given user's trashed items (with the exception of superusers, who can view all trashed items) should be viewable separately from the list of active items
 - Trashed items should not be viewable or editable while they are in the trash
 - Trashed items can be restored and viewed/edited normally post-restoration, and they should appear in the database of active items
 - A suite of automated tests that validate all of the aforementioned criteria
