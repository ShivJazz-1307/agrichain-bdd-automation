Feature: Longest substring without repeating characters
  As a user
  I want to enter a string and submit it
  So that I can see the length of its longest substring without repeating characters

  Background:
    Given the user is on the input page

  @smoke
  Scenario: Valid string shows the correct length
    When the user enters "abcabcbb" in the input field
    And the user clicks the Submit button
    Then the user is taken to the result page
    And the output label is "Output is:"
    And the output value is 3

  @regression
  Scenario Outline: Output is correct for different inputs
    When the user enters "<input>" in the input field
    And the user clicks the Submit button
    Then the user is taken to the result page
    And the output value is <expected>

    Examples:
      | input    | expected | note                           |
      | abcabcbb | 3        | repeating pattern              |
      | bbbbb    | 1        | all same characters            |
      | pwwkew   | 3        | substring, not subsequence     |
      | a        | 1        | single character               |
      | abcdef   | 6        | all unique                     |
      | abba     | 2        | duplicate before window        |
      | dvdf     | 3        | window restart                 |
      | a b c    | 3        | spaces count as characters     |
      | aA       | 2        | case sensitive                 |
      | 12!@12   | 4        | digits and special characters  |

  @regression
  Scenario: Back to Home returns to the input page
    When the user enters "abcabcbb" in the input field
    And the user clicks the Submit button
    And the user clicks the Back to Home button
    Then the user is taken to the input page
    And the input field is empty
