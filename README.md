# Securing APIs using OAuth 2.0 with GitHub and Auth0

## Result Analysis
I. What happens when a user accesses /profile without logging in?
- the user will encounter the 'Unuathorized' message and will not be able to see the contents of that route.


II. What data is returned after successful login?
- the user's information in a json format.

III. Why is OAuth considered more secure than traditional login?
- compared to username and password, Oauth provides temporary token that will allow access without sharing your credentials.

IV. What challenges did you encounter?
- mainly the configuration part in github side, i almost got lost in the settings page even though i've been using github for years. i didn't know this feature existed.

V. What did you learn from this activity?
- implementation of oauth in simple api.