from django.http import JsonResponse
from django.shortcuts import render
import random
import json

from .catalog import DOWNLOADS, GAMES


animals = ['tiger', 'elephant', 'giraffe', 'hippopotamus', 'cheetah']

wrong_messages = ["Better luck next time!", "Try again!"]


def home(request):
    return render(request, 'home.html', {'downloads': DOWNLOADS, 'games': GAMES})

def select_game(request):
    return render(request, 'select_game.html', {'downloads': DOWNLOADS, 'games': GAMES})

def records(request):
    # The records themselves are kept in the player's browser: see static/records.js
    return render(request, 'records.html')

def animal_hangman(request):
    if request.method == "POST":
        # Parse JSON data from the request body
        data = json.loads(request.body)
        guess = data.get('guess', '').lower()

        # Validate guess
        if len(guess) != 1 or not guess.isalpha():
            return JsonResponse({'error': 'Invalid guess. Please enter a single letter.'})

        # Get the current game state from session
        word = request.session.get('word')
        if not word:
            return JsonResponse({'error': 'This game has expired. Please reload the page.'})
        guessed_letters = request.session.get('guessed_letters', "")
        guessed_wrong_amount = request.session.get('guessed_wrong_amount', 0)

        # Check if the guess was already made
        if guess in guessed_letters:
            return JsonResponse({'error': 'You already guessed that letter!'})

        # Process correct or incorrect guess
        if guess in word:
            # Update the word_tiles with the correctly guessed letter
            word_tiles = list(request.session['word_tiles'])
            for i, letter in enumerate(word):
                if letter == guess:
                    word_tiles[i] = guess
            # Join the list back into a string before saving it to the session
            word_tiles = ''.join(word_tiles)
            request.session['word_tiles'] = word_tiles
        else:
            word_tiles = list(request.session['word_tiles'])
            guessed_wrong_amount += 1
            request.session['guessed_wrong_amount'] = guessed_wrong_amount

        # Update guessed letters
        guessed_letters += guess + ", "
        request.session['guessed_letters'] = guessed_letters

        # Check for losing condition
        if guessed_wrong_amount >= 5:
            wrong_message = random.choice(wrong_messages)
            return JsonResponse({
                'word_tiles': request.session['word_tiles'],
                'guessed_letters': guessed_letters,
                'guessed_wrong_amount': 5,
                'message': f'You lost! The word was {word}. {wrong_message}',
                'game_over': True,
            })

        # Check for winning condition
        if '_' not in word_tiles:  # Use the updated word_tiles here
            return JsonResponse({
                'word_tiles': word_tiles,
                'guessed_letters': guessed_letters,
                'guessed_wrong_amount': guessed_wrong_amount,
                'message': 'You won!',
                'won': True,
                'game_over': True,
            })

        # Continue the game
        return JsonResponse({
            'word_tiles': request.session['word_tiles'],
            'guessed_letters': guessed_letters,
            'guessed_wrong_amount': guessed_wrong_amount,
            'message': 'Keep guessing!',
            'game_over': False,
        })
    else:
        # Pick a random word from the selected category
        word = random.choice(animals)
        
        # Initialize the game state in session
        request.session['word'] = word
        request.session['word_tiles'] = "_" * len(word)
        request.session['guessed_letters'] = ""
        request.session['guessed_wrong_amount'] = 0

        return render(request, 'animal_hangman.html', {
            'word_tiles': request.session['word_tiles'],
            'guessed_letters': request.session['guessed_letters'],
            'word': request.session['word'],
            'guessed_wrong_amount': request.session['guessed_wrong_amount']
        })

def african_president(request):
    return render(request, 'african_president.html')

def cat_owner(request):
    return render(request, 'cat_owner.html')

def prefecture_perfect(request):
    return render(request, 'prefecture_perfect.html')

def block_by_block(request):
    return render(request, 'block_by_block.html')

def bust_a_nut(request):
    return render(request, 'bust_a_nut.html')

def hammy_racing(request):
    return render(request, 'hammy_racing.html')

def hammy_stop(request):
    return render(request, 'hammy_stop.html')
