#!/usr/bin/perl
use strict;
use warnings;

# Sample text with email addresses
my $text = "Contact us at support\@example.com or sales\@company.org for more info. 
You can also reach John at john.doe\@mail.net or visit our website.";

# Regular expression to match email addresses
my $email_regex = qr/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/;

print "Looking for email addresses in the text:\n";
print "$text\n\n";

# Find all matches
while ($text =~ /($email_regex)/g) {
    print "Found email: $1\n";
}