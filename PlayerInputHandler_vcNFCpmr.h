// PlayerInputHandler_vcNFCpmr.h
// Declaration of the player input handler class for Unreal Engine

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "PlayerInputHandler_vcNFCpmr.generated.h"

// Forward declarations
class UInputAction;
class UInputMappingContext;
class AMyCharacter;

/**
 * Player input handler class that manages player input in Unreal Engine.
 * Uses the Enhanced Input system to handle character movement, jumping, and looking.
 */
UCLASS()
class PlayerInputHandler : public APlayerController
{
    GENERATED_BODY()

public:
    // Constructor
    PlayerInputHandler();

    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

protected:
    // Input actions
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* JumpAction;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* MoveAction;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* LookAction;

    // Input mapping context
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputMappingContext* DefaultMappingContext;

    // Callback functions for input actions
    UFUNCTION()
    void OnJumpActionStarted(const FInputActionValue& Value);
    
    UFUNCTION()
    void OnJumpActionStopped(const FInputActionValue& Value);
    
    UFUNCTION()
    void OnMoveAction(const FInputActionValue& Value);
    
    UFUNCTION()
    void OnLookAction(const FInputActionValue& Value);

private:
    // Reference to the controlled character
    AMyCharacter* ControlledCharacter;
};