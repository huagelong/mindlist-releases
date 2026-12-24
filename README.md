# MindList

**English** | [简体中文](README.zh-CN.md)

Manage tasks, projects, and notes in MindList. Plan tasks on the calendar, track projects on a board, and jot down ideas. Local features, including collections and the focus timer, are free and require no account. Your work is stored on your device by default, so you can work offline.

**Free** lets you sync two devices per space using your own storage without an account. **Plus** permanently removes the custom sync device limit for a one-time payment ($19 early-bird on the web). It does not include MindList cloud storage. **Pro** and **Ultimate** offer monthly or annual subscriptions with 5 GB and 50 GB of MindList cloud storage respectively. Check the purchase screen for pricing, discounts and trial eligibility. Both remove the custom sync device limit while active.

Open **Settings → MindList account** and select **Create account**. After registration, enter the 6-digit code from your email under **Verify email**. Then sign in with your email and password.

If your only active plan is a gift from MindList, the account page explains that you won't be charged when it expires. For paid subscriptions, select **Manage subscription** to manage auto-renewal. On the web, **Subscriptions and billing** lists a link for each store where you have an active subscription. Dodo subscribers can also update their payment method through Dodo.

On iOS, open **Settings → MindList account**, sign in with the account you used to buy the plan, and tap **Restore purchase**. If you have an App Store subscription, tap **Manage App Store subscriptions** to review or cancel it. For other subscriptions, use the original payment provider.

To permanently delete your account, avatar and MindList cloud data, select **Delete account** at the bottom of the account page, enter your password and select **Permanently delete account**. Data on your devices and in your own storage stays in place. Deleting your account cancels Dodo subscriptions. To stop App Store or Google Play renewals, cancel in the relevant store.

A separate **Plus** purchase stays active after a subscription expires. In builds with offline licensing, each device can use unlimited custom sync for up to 24 hours after each online check during the first 30 days after purchase. Temporary access ends at the 30-day mark. Each device then needs one successful online check to save a permanent license. Custom sync can verify that license locally and still needs access to your own storage. Sign in again after switching devices, reinstalling the app, or signing out. MindList checks for refunds when you sign in. If a network problem interrupts the check, MindList retries during the next custom sync. You can keep using a valid local license in the meantime.

When you register, MindList saves the approximate country or region of your connection. When you purchase Plus or pay for a Pro or Ultimate subscription, we save the billing country or store region supplied by the payment provider. Administrators use these codes to count registrations and purchases by region.

**Usage statistics** are on by default. Before the first report, MindList explains what it collects and why. You can turn reporting off then or later under **Settings → Privacy and security → Usage statistics**. When enabled, the app reports its version, operating system version and processor architecture. The server also records the connection’s public IP address and approximate region. Administrators can view daily active devices, first launches and breakdowns by platform, app version and region.

**We keep individual reports, including the full public IP address, permanently.** After 7 days in the statistics database, we move reports to Cloudflare R2 with restricted access. If the transfer fails, the originals stay in the database until it succeeds. Turning off usage statistics stops new reports. See the [Privacy Policy](https://mindlist.devinghub.com/privacy).

Select **Forgot password?**, type your registered email address and select **Send code**. Type your new password twice, enter the code and select **Reset password**. Codes for email verification and password resets expire after 5 minutes. If the code is incorrect, check the latest email. If it has expired, select **Resend code**. Check your spam folder if the email hasn’t arrived.

## What you can do

Select Configure sync in the first Inbox tip to choose official sync or your own cloud storage. You can also work locally and open Settings → Sync later. Use the same encryption password on all devices. Sync the original device first. Once it succeeds, sync the other device and check a recently edited task. If something goes wrong, check the sync logs for errors.

The Inbox shows you how to add your first task and work with several tasks at once. The task editor explains how to set up recurring tasks, and the calendar shows where to copy your weekly report. Desktop tips include keyboard shortcuts. Select Skip to end a page’s guide. To see the tips again, go to Settings → About → Show guides again.

Screenshots show the current Windows interface with English sample content. The website provides screenshots for all nine interface languages, including the focus timer.

On desktop, right-click tasks, notes, folders, note tabs, or collection entries to open their menus at the pointer. Menus adjust their position near the window edges. Text and image menus in the editors open near the selection.

### Inbox and tasks

Capture tasks as they come up, set priorities and due dates, and see today's and overdue work together. Repeat a task daily, weekly, monthly, or yearly. You can pick several weekdays and set an end date. Inbox and All Tasks show the earliest unfinished occurrence of each series. Check it off to see the next one. Friday's reminder still runs even if you haven't checked off Tuesday's task. Search your tasks or filter them by project, tag, priority, and date.

On desktop, **Inbox**, **Today**, **All tasks** and **Projects** show up to 20 items per page.

In **Inbox**, **Today** and **All tasks**, **Select all across pages** selects matching tasks on every page. In **Archive**, **Select all on this page** selects only the current page. Changing pages clears the selection.

Completing multiple tasks skips tasks that are already complete and keeps their original completion times. If an error occurs, the operation stops. Undo reopens only the tasks completed in this batch.

In **All tasks**, choose **Delete completed tasks** and select tasks completed more than 7, 30 or 90 days ago. Check the count before confirming. It includes tasks hidden by search or filters. The tasks and their attachments will be permanently deleted. Archived tasks and linked notes will be kept. If the matching tasks change before you confirm, nothing is deleted. Choose the time range again.

Permanently deleting a task also removes its attachments. Linked notes are kept. For recurring tasks, **This and following tasks** deletes unfinished occurrences and their attachments from that date onward. Completed tasks are kept.

Open **Tags** and choose **Task tags** or **Note tags** before creating a tag. The two types can share a name. The task editor only shows task tags, and the note editor only shows note tags.

Task tag counts exclude archived tasks. Deleting a tag removes it from archived tasks too.

If tag counts fail to load, select **Retry**. You can delete tags once the counts load. Deleting a tag keeps your tasks and notes. You can’t undo the deletion, and creating a tag with the same name won’t add it back to those tasks or notes.

On desktop, press Shift twice to open global search. With the search field empty, you can create a task, write a note or open the calendar. Enter a keyword to find tasks, projects, collections, collection items and notes. Press Tab for the next category or Shift+Tab for the previous one. Select a result with the up and down arrows and press Enter to open it. MindList highlights matches and scrolls to the first one. Highlights clear when you start editing or leave the content.

Global search shows the first 100 results in the selected category. If you only see tasks under All, switch to Projects or Notes to see matches there. Look for archived tasks and projects in Archive. The search field on each page filters only the current list.

To find archived tasks or projects, open Archive. Search Tasks by task title or project name. Search Projects by name or description.

Task searches skip tasks in locked projects. You can find a locked project by name, but its description is excluded from search.

Restoring this task leaves its project unchanged. Restoring a project leaves its archived tasks in Archive under Tasks. Restore those tasks separately.

If an item can’t be restored, the batch stops. Items already restored stay restored. The rest remain in Archive.

On Windows and Linux, the + button for new tasks has a light theme-colored background and rounded corners. It sits just before Search in the window title bar and remains available when the sidebar is hidden. On macOS, it stays at the top of the sidebar. You can also use the new-task shortcut (Ctrl+N by default) or the New task button in an empty inbox. The desktop inbox keeps search, filters, and bulk actions above the list, without a separate quick-create bar. Android and iOS keep their existing creation controls.

New and existing tasks use the same single-column editor on desktop and mobile: project, column, due date, priority, recurrence, and tags sit above the rich-text editor. The properties area scrolls when needed to leave room for writing, and the save button stays above the mobile keyboard. Changes save automatically, and Save and close saves any remaining edits before returning to the list.

Type “Submit report tomorrow at 10 am” in the task title. MindList detects and saves the due date on your device. Check the preview and select **Due date** to adjust it. Choose when to receive notifications in **Settings → Deadline reminders**.

Select the due date in the task editor to set the date and time together. Enter dates as yyyy/MM/dd and times in 24-hour format (00:00 to 23:59). The picker opens below the due date on desktop and from the bottom of the screen on mobile. Select the × beside the due date to clear it.

00:00 is the start of the selected day. The last minute is 23:59. For example, if a task is due at 00:00 on Friday, the one-hour reminder is set for 23:00 on Thursday.

<img src="screenshots/inbox.png" alt="MindList task inbox" width="760">

### Projects

Break a larger goal into steps and track them on a board. New projects start with To Do, In Progress, and Done columns. Drag tasks between columns or reorder the columns. Creating a task in a done column or moving it there marks it as complete. Moving a completed task to a regular column marks it as incomplete. Changing the **Done column** setting leaves existing tasks unchanged.

In Manage board columns, choose where to move the tasks before deleting a column. MindList moves every task in the column, including archived tasks and those hidden by filters, then permanently deletes the original column. Tasks keep their completion and archive status.

Open Archive to restore archived projects and tasks or delete them permanently. Archiving a project leaves its tasks in their current lists. While the project is archived, MindList won’t generate new occurrences of its recurring tasks. Permanently deleting a project removes all its tasks, including archived ones, and their attachments. Linked notes are kept.

<img src="screenshots/board.png" alt="MindList project board" width="760">

### Notes

Type the note title on the first line and the body below it. MindList saves changes automatically. Use headings, lists, tables, images, and attachments, and export notes as PDF, Word, Markdown, or HTML.

Deleting multiple notes stops at the first error. Deleted notes and their attachments can’t be recovered. The remaining notes stay in the list.

MindList does not encrypt exported notes. Anyone with the file can open it. MindList includes local images from the note. Save other attachments separately. Markdown keeps links to online images. PDF, HTML and Word files show a message in place of each online image.

On desktop, drop .md or .markdown files onto the notes list to create one note per file. If only some files import successfully, check the file named in the message. Retry only the failed files to avoid duplicate notes.

Organize notes in folders or filter them by tag. Open **Filter notes by tag**, then search for and select a tag. Choose **All tags** to clear the tag filter.

To move a subfolder out of its parent, choose “Move folder” and then “Top level”. Its notes and subfolders move with it. To take a single note out of its folder, choose “Move to folder” from the note menu and select “Unfiled”.

Export labels, reminders, and error messages use your app language. If you switch languages while deleting a task, testing a connection, or running a backup, the full error message appears in the new language. Connection test errors include the HTTP status code when available. Existing errors in the sign-in form, sync settings, project editor, and attachment size settings also switch languages. You can keep your entries without submitting the form again.

Set separate limits under **Settings → Application → Image and attachment size limits**. Tasks, notes and collections share the same limits. Each image can be up to 5 MB by default, and each other file up to 10 MB. You can set each limit to a whole number from 1 to 100 MB. If a file is too large, compress it or raise the relevant limit, then add it again.

When you check for updates, MindList tells you if the request timed out, you sent too many requests, or the service is unavailable.

MindList uses your language for the default columns of new projects and the titles of task copies. Existing titles and columns stay unchanged.

Edit table cells directly in notes, tasks, and collection entries. Use the table controls to insert or delete rows and columns or fit column widths to the content.

The media library offers grid and list views. In **Media library**, search by file name or source title, or filter by task, note or collection entry. Locked private attachments stay out of search results. Clear the search field, select **Unlock to view** and search again.

Clearing the search field keeps your filters. To also reset the file type and source, select “Clear search and filters”.

Select an image to preview it. Selecting another file opens it in the default app on desktop or brings up the save dialog on mobile. Choose **Save a copy** to keep a separate file.

Choose **Open task**, **Open note** or **Open collection entry** to see where the file is attached. Permanently deleting an attachment from the media library also removes it from its source, including any instances of the image in the text. The task, note or entry remains.

Select a saved image in the text of an existing task, note or collection entry and choose Remove image. If you removed it by mistake, choose Undo before the message disappears.

Check the file name before deleting a saved attachment from a task or collection entry. Choosing Permanently delete removes it immediately. Discarding your edits won’t bring it back. To delete a file attached to a note, use the Media library.

In Statistics, the completion rate is the percentage of unarchived tasks you’ve completed. One chart shows how many tasks you completed each day for the last 14 days. Another adds up completed tasks for each day of the week over the last 90 days, including weekends.

Project progress excludes archived projects. Their unarchived tasks still count toward the task total.

Changing the date range affects only the task and note activity chart. It uses the creation date, the last edit date and, for tasks, the completion date. Each item counts once per day.

On desktop, **Settings → Editor → Content width** applies to notes, tasks and collection entries in dialogs, full-screen editors and the collection workspace. The default, **Limited line width**, centers the text in a column up to 800 logical pixels wide. Choose **Full width** to use the available space.

Rich text uses compact paragraph, list, and quote spacing, with consistent heading sizes and table text across notes, tasks, and collection entries. Desktop editors also share the same padding around the text.

To create a heading, type one to six `#` characters at the start of a line and press Space. This works with desktop and mobile keyboards.

<img src="screenshots/notes.png" alt="MindList note editor" width="760">

### Collections

Keep meeting agendas, handoff notes, reference material, and checklists together in collections. The first line of each entry is its title. Search by collection name or entry text. If a collection name matches, all its entries appear. When moving an entry, search for the destination collection by name.

Browse collections in **Collection view**. Switch to **Workspace view** to read one collection in its saved order. On wide screens, edit rich text, images, and attachments in the right pane. MindList saves changes before you switch entries, collections, or views. On smaller screens, tap an entry to edit it. If a preview opens first, tap the edit button.

If you clear a new entry and close it, MindList removes it. You can’t save an existing entry while it’s empty. Add text, an image or a file, or close the editor and choose **Discard changes** to keep the last saved version. This won’t restore permanently deleted attachments.

**Permanently delete entry and attachments** takes effect immediately, without confirmation. You can’t undo this action.

Before deleting a collection, check the total in the confirmation dialog. Deleting the collection permanently removes all its entries and attachments, including entries hidden by search.

<img src="screenshots/collections.png" alt="MindList collections" width="760">

On mobile, tap tabs or swipe left and right to switch between Today and Calendar, focus modes, task and note tags, archived tasks and projects, or media types. Tabs stop at either end. Swiping inside the calendar changes the week or month; swipe across the Today / Calendar tabs or the calendar toolbar to switch pages. Project boards and collection boards also support swiping between columns on narrow screens.

### Calendar

Open **Holidays** in the calendar toolbar to search for and select one region. Tap a date on mobile or hover over it on desktop for details. For mainland China, Hong Kong, Macao and Taiwan, you can toggle lunar dates, solar terms and traditional festivals separately. These settings stay on this device. Holidays and make-up workdays leave tasks and reminders unchanged.

On your phone, tap Month view below the calendar to show one week. Use the arrows to move back or forward a week. Tap Week view to return to the full month.

The weekly report groups unarchived tasks completed this Monday through Sunday by project. Selecting another date keeps the report on the current week. The report replaces task titles in locked projects with “Private task”. Project names and completion dates remain visible.

MindList creates recurring tasks for a rolling 30-day period starting today. Edit or check off each occurrence separately. A gray repeat icon marks a read-only preview. You can stop repeating a task and keep the occurrences already created.

<img src="screenshots/calendar.png" alt="MindList calendar" width="760">

Reminders apply to unfinished tasks with a deadline. Archived tasks are excluded. By default, MindList reminds you one hour before the deadline and again when the task is due. To stop both reminders, turn off Remind at deadline and set Remind before deadline to Off.

In Settings → Deadline reminders, choose how early to be reminded. On mobile, scheduled reminders can appear while the app is closed. If you miss a reminder, check that your system allows notifications from MindList. On Windows and Linux, keep MindList running.

Turning off deadline reminders in MindList leaves focus timer and special day alerts unchanged. Turning off MindList notifications in your system settings blocks all three types of notifications.

On Android, iOS and macOS, go to **Settings → Permissions** to check notification and microphone access. Select a permission marked **Not allowed** and follow the system prompts. If you see **Unknown**, check the permissions for MindList in system settings.

Under **Settings → Application → Voice input**, you can choose the recognition language and download or delete speech models. Once the required models are installed and voice input is turned on, a microphone button appears in Inbox quick add and in the task, note and collection editors for on-device speech-to-text. Select Cancel to stop recording while keeping already recognized text. Only one editor can record at a time.

The interface supports Simplified Chinese, Traditional Chinese, English, Japanese, Korean, German, French, Spanish and Portuguese. Choose Warm Clay, Blueprint, Aqua or Ink under **Settings → Application → Theme template**. The theme button at the top of the window switches between light and dark modes.

On Windows, turn on **Settings → Desktop → Keep running when the window closes**. Click the MindList icon near the clock to reopen the window. To quit, right-click the icon and choose **Quit**. To change the shortcut for minimizing or showing the window, go to **Settings → Application → Keyboard shortcuts**, click the shortcut, press the new keys together and select **Save**.

To reset one shortcut, click the reset icon at the end of its row, or select **Use default keys** and then **Save** in the editor. If the default keys conflict with another action, change the shortcut for the action named in the message first.

If your shortcuts won’t load, select **Retry**. If MindList can’t read the saved format, you can select **Reset all shortcuts**. Confirming clears all custom shortcuts and leaves other settings unchanged.

By default, press G and then F within one second to open the focus timer. Press G and then M to open the media library. Keyboard shortcut help shows your current keys.

On Windows and Linux, press Ctrl+Alt+B to show or hide the sidebar. Press Ctrl+Shift+Alt+B to switch between icons and the full menu. If the sidebar is hidden, this opens the full menu. On macOS, use ⌘⇧⌥B to expand or collapse the sidebar. You can change these shortcuts under Settings → Application → Keyboard shortcuts → Navigation shortcuts.

In Inbox, Today and All tasks, the default Ctrl+A shortcut (⌘A on Mac) selects all tasks that match the current filters across all pages. Press it again to clear the selection. Exported .mindlist backups include your custom shortcuts.

The [help center](https://mindlist.devinghub.com/help) has step-by-step desktop guides with screenshots generated from the current app in each interface language. Each chapter links back to the guide and has a topic menu. Select a screenshot to view it at full size. Open Help in the app to see the guide in your selected language.

### Focus timer

Start a 25-minute pomodoro or count up from zero. You can link a task to the timer. Only full pomodoros count toward your goal. Ending early or using Count up adds only to your focus time. Focus history shows the 30 most recent sessions. Older sessions still count toward your totals. In Timer settings, choose how long to focus and rest, how many pomodoros to complete before a long break and how many to aim for each day. You can also turn on alerts for the end of each focus session or break. Clearing focus history permanently deletes all sessions and resets your totals. Linked tasks are kept.

You can link an incomplete, unarchived task. Deleting it keeps the timer running and preserves past sessions. You can choose another task before starting the next session.

In Special days, select the date field to open the calendar. Advance and same-day reminders are scheduled for 9 AM local time. The advance reminder shows the date of the upcoming event. Set the number of days to 0 to turn off advance reminders. You can turn same-day reminders on or off separately.

<img src="screenshots/focus-en.png" alt="MindList focus timer" width="760">

### Connect an AI assistant

Follow the [MCP setup guide for Codex, Claude Code and Cursor](https://mindlist.devinghub.com/help/mcp) to try a read-only request and choose permissions.

On desktop, open Settings → AI assistant connections. Turn on Allow local connections and follow the Connection guide in MindList. Quitting MindList disconnects the assistants.

By default, assistants can only read tasks and projects. All assistants share these permissions. To allow edits, first allow reading the same content. Turning off read access also turns off editing. Reconnect your assistants after any change.

If you have multiple MindList windows open, manage permissions and the token in the window where connections are on. To switch windows, turn off Allow local connections in the first window, then turn it on in the other. If MindList reports that permissions have changed, connections stay off. Review the updated permissions and turn connections on again.

MindList keeps a local record of request hashes for the last 256 successful creations and note additions. If an assistant retries one of those actions with the same request ID and parameters, MindList skips the duplicate even after you switch windows or restart the app.

If another app is using port 17863, free the port and turn Allow local connections back on. If MindList can’t save the token or permissions, check your system’s secure storage and review the permissions. Then turn connections back on and update the token in each assistant.

You can allow assistants that support MCP to do the following. They cannot delete notes or attachments.

- Create, edit and move tasks or mark them as complete or incomplete.
- Create and edit projects or view task completion statistics.
- Read and create notes. Before an assistant can add text to the end of a note, close the note in MindList.
- Read or add images and file attachments in notes. Each of these four permissions is off by default. An image can replace a unique text reference in the note body without changing the rest of the note.
- Read, create and rename collections or add entries to them. Once you allow reading collections, you can separately allow assistants to move entries between collections or reorder them within a collection.

Assistants cannot read private items. They may send content you allow them to read to their model provider. Never paste the access token into a chat.

## Where your data lives

Tasks, notes, attachments, and collections are stored on your current device. With sync off, MindList does not sync this content to the cloud. Your AI assistant permissions still control what assistants can read. For sync across devices, choose one of these options:

- **Official cloud storage.** To view subscription options, open **MindList account** from sync settings. Sign up with an email address and choose Pro (5 GB) or Ultimate (50 GB), billed monthly or annually with a 14-day free trial. See the [MindList website](https://mindlist.devinghub.com/#pricing) for web pricing. Checkout shows the final price. Subscribe through the in-app payment page on desktop or the respective app store on mobile when available. In the web dashboard, open **Subscriptions and billing** to find the payment portal or purchase history for your channel. Where Dodo billing is enabled, subscribers can switch between 5 GB and 50 GB or upgrade from monthly to annual on the account page. The updated account page shows the subscription status, why a change is blocked, and what to do next. Check again requests a fresh plan preview. Subscriptions scheduled to end can change plans while paid time remains and will keep automatic renewal off. An active subscription removes the device limit for custom sync. If you already use official sync and your account has no active subscription, sync settings shows **Paused**. You can configure custom sync from the same page. Automatic sync checks for changes when the app opens and at the interval you set.
- **Your own cloud storage.** Connect AWS S3, Cloudflare R2, Alibaba Cloud OSS, Tencent Cloud COS, or another S3-compatible service. Enter your connection details and select **Test connection**. MindList checks that it can list, upload, download and delete files. It also checks the downloaded content and verifies overwrite protection. When the test passes, select **Save configuration**. After each save, select **Enable** next to your storage settings to turn on custom sync. Select **Pause** to stop syncing without losing your storage settings or schedule. Select **Edit configuration** to change them. The Free plan supports two devices per space. Your storage provider may charge for storage. Buy Plus once to remove the custom sync device limit permanently. Official cloud storage is sold separately. See the [MindList website](https://mindlist.devinghub.com/#pricing) for the web price. On desktop, accounts with an active subscription or a one-time purchase show My plan, which opens the account dashboard without another sign-in. Accounts without either show View purchase options, which opens the web plan page. The card highlights your current plan and groups the plan and subscription controls, with an explanation of where to manage payments and renewals. The app writes files directly to your provider.

To stop syncing temporarily, select **Pause** on that device. It stays linked. Unbinding preserves its projects, tasks and notes. Devices with unlimited device access automatically rejoin the next time they sync, even when official sync is disabled.

To unbind a device, open **Settings → Sync → Sync devices** on another device linked to the same space. Select **Unbind** next to the device you want to remove and check its name and ID before confirming. Clearing custom sync settings removes saved connection details and access keys from this device and keeps existing device links.

Free custom sync allows 2 devices per space. If both slots are taken, use the device you want to keep to unbind the other one. Then select **Sync now** on the new device. If this device is simply missing from the list, refresh **Sync devices** first.

If the device was unbound but the list didn’t update, refresh **Sync devices**. You don’t need to unbind it again. If **Storage usage** fails to refresh, **Last known usage** shows the most recent successful reading.

Under **Storage usage**, **Clear local cache** removes cached copies of attachments on this device. **Remove old cloud files** creates a local backup before deleting unused sync files from the cloud. Custom sync also syncs your changes before cleanup.

If you use custom sync on more than two devices, a linked device can reuse a successful online plan check for up to 10 minutes while you stay signed in. Restarting the app doesn't reset the timer. The cached result expires when your subscription ends or you sign out. Linking a new device requires a fresh check.

Pending edits are combined into batches to reduce network round trips. Edits made while sync is running wait for the next sync. Official uploads retry temporary connection failures and keep unconfirmed edits for a later attempt if retries fail.

When there are no pending edits, MindList can check for cloud updates while verifying local files. On supported servers, manual official sync combines four checks into one request when the device has a recent sync history. New changes and missing attachments are transferred as needed. Custom S3 storage continues to use direct requests.

When connecting directly to the official account service, MindList can try multiple addresses returned by your device. It uses the first connection that passes security checks and remembers that address for five minutes on the same network. After you switch networks, MindList checks again when it opens a new connection.

When the server provides timing details for a manual official sync, the sync log shows the Cloudflare location and how long account verification, subscription checks, and cloud reads took. The network estimate also includes client processing and other delays.

If you restart MindList within 10 minutes of verification, official sync can reuse read access while your subscription and credentials remain valid. Refreshing credentials for the same account and storage location can reuse open connections. The sync log includes preparation in the total time and shows how long authorization, connection setup, and data transfer took. If your subscription has expired, the sync status and log show the failure even before any files are transferred.

When recovering interrupted sync, MindList checks which edits were already published to avoid discarding later local edits. Conflicts with changes published by another device still favor the remote version.

Choosing a paid plan on the website keeps that selection through registration, email verification, and login. The account page shows the selected plan and a separate checkout button; signing in does not start a payment.

Dodo purchase emails identify the subscription or one-time device purchase and explain the next step for checkout, payment issues, refund failures, and expiration. They link to your account or MindList Support. Expiration notices explain local access, sync, and cloud data retention; your account shows your current access. Terms and privacy update emails link to the announced document version and the account review page, while keeping your previous consent records.

Account overview in the web dashboard shows your plan, expiry date, payment channel, and official storage use, with a link to manage your plan. An empty space includes expandable app setup instructions. Local data and custom storage are not counted here. Password changes and account deletion are under Account and security; terms and privacy have their own tab. Use the language menu in the top-right corner of the web dashboard to set the language for future account emails, including verification codes, Dodo purchase notices, and terms and privacy updates. When you sign up on the web, your first verification email uses the registration page language.

The Dodo admin page shows the payment environment set by the Worker deployment.

Official storage offers six R2 locations. You can choose a location right away or compare the time it takes to upload and download a test file in each region. A lower time in milliseconds means a faster transfer. Existing encrypted files are copied before the switch; if the move fails, the original location remains in use.

If MindList reports an older cloud sync format, back up each device first. Open **Settings → Sync → Overwrite synced data → Choose data to keep**. Select the copy on this device or in the cloud. MindList creates an encrypted backup on this device first. Changes saved only on the side you overwrite will be lost.

On Windows, macOS, and Linux, choose an empty local folder under Settings → Data storage location. Quit and reopen MindList to copy your data, attachments, backups and speech models. MindList uses the new folder once copying finishes and keeps the original files. On mobile, the operating system provides the app's storage location.

## Data and security

- **Backups and synced files are encrypted.** Set an encryption password to protect local backups, exported backups, and files uploaded to official or personal cloud storage. The password is kept in the current device's secure storage. MindList cannot see or reset it.
- **Your account password is separate.** An account password can be reset by email. If you lose the encryption password, you cannot restore the backups and cloud copies it protected. Changing the encryption password affects only this device. Keep the old password to open existing backups and sync with cloud data encrypted with it.
- **MindList only supports `.mindlist` backup files.** Open **Settings → Backup & import**. Select **Export encrypted backup** and choose a folder for the encrypted `.mindlist` file. **Back up now** saves a copy on this device.

  MindList keeps up to 10 manual and automatic backups in total. Adding another deletes the oldest one.

  Select **Choose backup file** and open a `.mindlist` file. Enter the encryption password used to create it. Check the backup date, time and item counts before selecting **Import**.

  The import preview also shows the number of collections, collection entries and attachments.

  To restore a backup from this device, check its date and time under **Local backups**, select **Restore** and enter the encryption password used to create it.

  Local backup types appear in the current app language. If a backup file is missing, check whether it was moved or deleted. If it is damaged or has been modified, use another backup.

  Before importing or restoring, MindList automatically backs up your data using this device’s current encryption password. It then replaces the data on this device with the selected backup. To get your previous data back, restore the automatic backup under **Local backups**.

  If sync is on, MindList will try to sync as soon as it replaces the data on this device. A successful sync replaces your cloud data. Changes saved only in the cloud will be lost. Other devices will receive the changes when they next sync.
- **Official storage holds encrypted content.** MindList can see your email, plan, storage use, and connected devices, but cannot read your tasks, notes, or attachments. If the space fills up, you can still view existing content; uploads resume after you free space or upgrade. Deleting an account removes its registered encrypted files from official storage but does not delete local data or files in storage you own. Manage Google Play and App Store subscriptions through those stores.
- **Your storage provider receives encrypted files.** Storage credentials stay in the device's secure storage and are not included in backups. Clearing sync settings disconnects that device without deleting cloud files.
- **Sync connections use encryption by default.** An unencrypted address is allowed only on a local network after explicit confirmation. If two devices edit the same item at once, the version that syncs first is kept; the other unsynced change can be overwritten. The sync log records the conflict.
- **Track sync progress.** Open Settings → Sync → View sync logs. Use the run ID to follow downloads, attachment decryption, database merges, and uploads. The log records time spent verifying the encryption passphrase and checking local attachments, even when nothing has changed. For custom sync, the log shows the number of account and storage requests, time spent on authorization, and whether the app used a cached result. For direct connections, it also shows time spent on DNS lookup, connection setup, the TLS handshake, and waiting for a response. It records large batches at intervals. You can export the last 30 days of logs as text.
- **Fewer account checks.** Linked devices can reuse an online authorization for up to 10 minutes within the same session, until the subscription expires. Each sync still checks the cloud device list. If nothing changed, you can refresh storage usage manually in sync settings.
- **Check format compatibility.** A successful connection test confirms storage access. If sync fails because the cloud uses a newer format, the log shows both format versions. Back up local changes and update MindList on this device to a compatible version.
- **Faster first sync after restarting.** Windows, macOS, Linux, and Android use system encryption libraries when available. Your sync settings and existing data stay the same.
- **Recover after a connection loss.** While MindList is in the foreground, it schedules up to three retries after a temporary network error. Reconnecting on Android or getting a new network address on Windows, macOS, or Linux can trigger a pending retry sooner. Password and format errors need your attention. Check the sync log for details.
- **Working data on the device is not fully encrypted.** Set an operating-system screen lock and protect the local data folder. The separate "private" setting hides marked projects, notes, and folders from casual viewing, but project names and note titles remain visible. Its password is set per device, cannot be recovered, and does not protect copied data files. To change your private password, enter the current private password for this device, select **Next** and enter the new one twice. Changing it locks all private content on this device.

  By default, entering your private password unlocks all private content on this device for 5 minutes. You can also choose 1 minute, 15 minutes or “Until app exits”.

  With “Current item only”, unlocking a project also unlocks its tasks. Unlocking a folder also unlocks its notes. If only the note is private, only that note unlocks.

  Changes apply the next time you unlock. To lock all private content immediately, select “Lock now” or quit MindList.
- **Voice recordings are temporary.** Audio used for recognition is not saved or uploaded. Runtime logs stay on your device and are not sent automatically.
- **Debug mode** controls runtime logging. Sync logs are recorded even when it is off. Up to 5,000 runtime log entries from the last 7 days are kept. Clear the two logs separately. Clearing sync logs leaves any sync events already recorded in runtime logs.

## Download

The [website download section](https://mindlist.devinghub.com/#download) offers packages by platform, architecture, and format. All published packages are also on [GitHub Releases](https://github.com/huagelong/mindlist-releases/releases).

| Platform | Packages |
| --- | --- |
| Windows | x64 or ARM64; installer or portable ZIP |
| macOS | Apple silicon (ARM64) or Intel (x64) ZIP |
| Linux | AppImage and compatibility AppImage for x86_64; DEB for amd64/arm64; RPM for x86_64/aarch64 |
| Android | APK for arm64-v8a, armeabi-v7a, or x86_64; arm64-v8a suits most phones |
| iPhone / iPad | App Store coming soon |

Google Play is also coming soon. The website downloads the release confirmed in the admin dashboard from R2 and shows its notes and published history. If the package list is unavailable, use the GitHub release-page link.

Download MindList from the official website or release page. To check for a new version in the app, go to **Settings → About → Check for updates**. If you turn off **Show update alerts at startup**, MindList still checks at startup and only prompts you to install required updates.

On Windows, macOS and Linux, select **Download update**. MindList downloads the matching package and verifies its size and SHA256 hash. When the file is ready, select **Install and restart**. If you see **Open update link**, follow the instructions on the page that opens.

The desktop app stays open if the update helper fails to start. If Windows cannot launch the new portable executable, macOS refuses to open the new app or a Linux AppImage fails during its first two seconds, MindList restores and reopens the previous version. This requires a client with the new updater. Native upgrades still need testing on all three systems.

The update dashboard has three tabs: **PC + standard Android**, **App Store**, and **Google Play**. Configure store versions and notes separately, and enable them once the store release is available. Android clients with an available Play Store show the notes and open Google Play to update. Play installations keep using the store if it becomes unavailable; other Android installations use the confirmed APK release.

If Play cannot open, a website download is offered only to non-Play installations whose signature matches a compatible newer APK. This requires the new client and publisher. Store rollout and device upgrades still need verification.

## Publishing

Under **Users → Subscriber compensation**, administrators can set 1–365 whole days per batch. The form starts at 10 days. The preview shows the selected duration and estimated recipient count, and batch history shows the confirmed duration.

Maintainers run **Build and publish MindList** from this repository's Actions tab with a `vX.Y.Z` tag already pushed to the private `huagelong/mindlist` repository. The workflow checks that the tag belongs to its `main` branch, builds every supported platform, uploads the final packages to a draft Release, and uploads all 15 verified packages to a dedicated R2 bucket. It then publishes the GitHub Release and submits a pending version to the admin dashboard. Links, version, build number and initial notes are filled automatically. Review or edit the notes and choose **Confirm publication** to update the website and clients. Saving notes alone keeps them private until confirmation.

New releases use `8000 + GITHUB_RUN_NUMBER` as the build number. The workflow checks that all three website APKs have that exact `versionCode` before it uploads them. Select the Google Play track with `play_track`. Both `alpha` (closed testing, default) and `production` save the signed AAB as a draft. Submit it for review manually in Play Console when ready. Enable `play_only` to publish an existing GitHub Release to Play using its original build number. The keystore must match the upload certificate registered in Play Console. Set the repository secret `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON` to the service account JSON with production release access for MindList. Check that the build number exceeds all version codes already used in Play Console. Build and upload the App Store IPA manually using the same source tag and build number. Enable each store channel in the dashboard once its release is available.

Enter the product IDs for Pro, Ultimate and optionally Plus on the Google Play and App Store pages in the MindList admin dashboard. Deploy the product API before releasing the updated app. After that, reopen or refresh the account page to pick up changes. No GitHub product variables or rebuilds are needed. Older versions still use their built-in IDs.

If the store shows a purchase that’s missing from MindList, don’t buy it again. Sign in with the same store and MindList accounts you used to buy it. Open **MindList account** and tap **Restore purchase**. Refunded orders can’t be restored.

Google Play license testers can verify subscriptions and Plus on production. Test purchases don’t appear in paid orders or revenue reports. Test Plus purchases only work online.

The admin site shows management tools only. Open **All orders** to filter by channel or search by full email address, MindList order ID or payment provider transaction ID. The **Test** tab includes the current status of Google Play test access. For your own plan, orders and security settings, use your [MindList account](https://mindlist.devinghub.com/app).

For offline licensing, save the Ed25519 signing private key in the admin dashboard under System settings. Set the repository variable `MINDLIST_BUYOUT_PUBLIC_KEY` to the matching Base64-encoded 32-byte raw public key. For manual builds, pass the public key with the same `--dart-define` name.

Google Play internal test bundles are built locally from the private source repository with `tool/build_play_test_bundle.ps1`, using the original upload key. Maintainers upload the signed AAB to Play Console. This public repository does not build or publish Play test bundles.

Repository secrets `MINDLIST_SOURCE_TOKEN` (read-only access to the private source repository), `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, and `ANDROID_KEY_PASSWORD` are required. Repository variable `ANDROID_KEY_ALIAS` is also required. R2 distribution also requires secrets `RELEASE_R2_ACCESS_KEY_ID`, `RELEASE_R2_SECRET_ACCESS_KEY`, `RELEASE_INGEST_TOKEN`, and variables `RELEASE_R2_ENDPOINT`, `RELEASE_R2_BUCKET`, `RELEASE_DOWNLOAD_ORIGIN`, `MINDLIST_RELEASE_API`. Configure the same ingestion token and download origin on the Worker and apply D1 migration `0044` before deployment. Use separate release buckets for staging and production. The workflow uses this repository's `GITHUB_TOKEN` to write the Release. Build caches and intermediate build artifacts are not retained; the Pages workflow uses a site artifact. Temporary build files are removed with the hosted runners. Published Release packages remain available for download.

The Windows installer defaults to `%ProgramFiles%\MindList` and requests administrator permission when it starts. An "Unknown publisher" warning may appear because the installer does not yet have a commercial code-signing certificate. On Android, download the APK and follow the system's installation prompts.

Set R2 build retention under **System settings → Release settings**. The default is three complete builds, with a minimum of one, including the current public build. Changes apply on the next build registration. A limit of one also keeps the incoming build while it awaits confirmation. GitHub packages and published notes remain available after R2 cleanup. No fixed per-platform latest package links or new Pages `latest.json` are generated. Before tagging, maintainers fill in the nine language sections in `docs/release-notes/vX.Y.Z.md` in the source repository. That file supplies the GitHub Release body and the initial notes for desktop and direct Android downloads. Retries preserve dashboard edits. The website and apps show notes in the selected language. Google Play and App Store notes are entered separately. The website shows the most recent 50 confirmed records.

Installers use R2 Standard through a custom HTTPS download domain. Uploads explicitly select Standard and set immutable one-year cache headers. Separate production and staging buckets and domains have been created, and the four production repository variables are configured. The active cache rule covers both download domains under `/releases/`, respects origin TTLs and does not store HTTP errors. Small test files with all six installer extensions hit the cache on both domains and passed range-download checks.

On December 1, 2026, `v1.6.26` (installer build 2012) completed all platform builds and uploaded 15 packages to GitHub Release and R2 Standard. Recovery run `46611365853` registered the build as pending in the production dashboard. Version, build, URLs, SHA256 hashes and editable notes were filled automatically. The current-version pointer remains unset; an administrator must review the notes and confirm publication before the website or clients offer this version.

All 15 GitHub assets match the dashboard manifest's sizes and hashes. All three Android APKs have a verified signing-certificate SHA256 in the manifest. Every R2 download address passed size and cache-header checks. A full Windows x64 installer download matched its SHA256, and a subsequent range request returned 206 with a cache HIT. The 15 packages total about 849 MB; the largest is about 88 MB, below the current Free plan's 512 MB cache limit. R2 egress is free; storage and operations remain usage-based. Seven-build retention has automated coverage; live rotation across seven builds and native upgrades on Windows, macOS and Linux still need verification.

Publication of the existing source `dev` branch, including data format 12→13 and changeset format 5→6, was explicitly approved on December 1, 2026. Older sync spaces may require forced alignment, retaining one side and replacing content unique to the other. Existing per-platform settings are not converted to package manifests. The first client with the new updater must be installed before it can install later updates.

The release workflow no longer uploads Sentry symbols because the client no longer includes Sentry. Linux ARM64 and iOS use Microsoft's ONNX Runtime 1.15.1 NuGet package with a pinned SHA256 instead of unavailable upstream archives. The iOS build checks that the C API entry point remains linked.

If R2 upload or dashboard submission fails after all platform checks pass and all 15 installers reach the Release, run the workflow again with the same tag and set `resume_build_number` to the existing installer build number. The Release may still be a draft. This mode checks the source and all 15 existing assets, verifies or fills missing immutable R2 objects, publishes the Release, and retries registration and cleanup. It skips package builds and leaves GitHub assets unchanged. Requests identify the publisher as `MindList-Release/1.0` so Cloudflare can handle it as an API client.

Administrators can see **Month-to-date usage cost** on the **Monitoring** page and in the hourly monitoring email. Both show the total and a breakdown for Workers, D1, and R2 at Cloudflare's published rates.

The hourly email also shows today's and yesterday's first launches, estimated active devices, registrations, first paid subscriptions, and one-time purchases. It includes 30-day breakdowns by platform, app version, and region for usage, and by country for registrations and purchases. Dates are in UTC.

On **Scheduled tasks**, administrators can review run history, run tasks on demand, and change or pause production schedules for monitoring, legal notices and old storage cleanup, and daily maintenance.
Administrators can save the Cloudflare scheduling token under **System settings**.
The schedule picker uses Beijing time and generates a five-field UTC cron expression. Administrators can preview the next run or edit the expression directly.
